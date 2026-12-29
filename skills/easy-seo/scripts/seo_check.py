#!/usr/bin/env python3
"""On-page and technical SEO checker. Python 3.9+, standard library only.

  python3 seo_check.py https://example.com                 one page
  python3 seo_check.py https://example.com --crawl 30      up to 30 internal pages
  python3 seo_check.py https://example.com --html page.html   saved page source, no network
  Add --json for machine-readable output.
"""
import argparse
import ipaddress
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser
from collections import defaultdict, deque
from html.parser import HTMLParser
from urllib.parse import urldefrag, urljoin, urlsplit

UA = "Mozilla/5.0 (compatible; easy-seo-checker/1.0)"
MAX_BYTES = 5_000_000
SKIP_EXT = re.compile(r"\.(jpe?g|png|gif|webp|avif|svg|ico|pdf|zip|mp[34]|webm|css|js|xml|woff2?|docx?|xlsx?)$", re.I)
RETIRED_RICH_RESULTS = {"FAQPage", "HowTo"}
ORDER = {"high": 0, "medium": 1, "low": 2}


class Page(HTMLParser):
    def __init__(self, base):
        super().__init__(convert_charrefs=True)
        self.base = base
        self.titles, self.h1s, self.canonicals, self.jsonld = [], [], [], []
        self.links, self.images_no_alt, self.insecure = [], [], []
        self.meta, self.hreflang = {}, {}
        self.lang, self.words, self.scripts, self.images = "", 0, 0, 0
        self._buf = None       # text collector for title / h1 / json-ld
        self._skip = 0         # inside script, style, noscript, template, svg

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "").strip() for k, v in attrs}
        if tag == "base" and a.get("href"):
            self.base = urljoin(self.base, a["href"])
        elif tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            if name:
                old = self.meta.get(name)
                self.meta[name] = f"{old}, {a.get('content', '')}" if old and "bot" in name else a.get("content", "")
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(urljoin(self.base, a.get("href", "")))
            elif "alternate" in rel and a.get("hreflang"):
                self.hreflang[a["hreflang"].lower()] = urljoin(self.base, a.get("href", ""))
            elif "stylesheet" in rel and a.get("href", "").startswith("http://"):
                self.insecure.append(a["href"])
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "img":
            self.images += 1
            if "alt" not in a:  # alt="" is correct for decorative images
                self.images_no_alt.append(a.get("src") or a.get("data-src") or "(no src)")
        if tag in ("img", "script", "iframe") and a.get("src", "").startswith("http://"):
            self.insecure.append(a["src"])
        if tag == "script":
            self.scripts += 1
            if a.get("type", "").lower() == "application/ld+json":
                self._buf = []
        if tag in ("script", "style", "noscript", "template", "svg"):
            self._skip += 1
        elif tag in ("title", "h1") and not self._skip:
            self._buf = []

    def handle_endtag(self, tag):
        if tag in ("script", "title", "h1") and self._buf is not None:
            text = "".join(self._buf)
            clean = " ".join(text.split())
            if tag == "script":
                self.jsonld.append(text)
                self._buf = None
            elif not self._skip:
                (self.titles if tag == "title" else self.h1s).append(clean)
                self._buf = None
        if tag in ("script", "style", "noscript", "template", "svg") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._buf is not None:
            self._buf.append(data)
        if not self._skip:
            self.words += len(data.split())


def assert_public(url, allow_private):
    """A crawled site must not be able to point us at localhost or a LAN / cloud metadata address."""
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError(f"not an http(s) URL: {url}")
    if allow_private:
        return
    try:
        infos = socket.getaddrinfo(parts.hostname, None)
    except socket.gaierror:
        return  # behind a proxy local DNS may fail; the request itself reports real errors
    # ponytail: DNS can change between this check and the request. Pin the IP if run as a server.
    if any(not ipaddress.ip_address(i[4][0].split("%")[0]).is_global for i in infos):
        raise ValueError(f"private address refused: {url} (use --allow-private for a local site)")


def fetch(url, allow_private=False, timeout=20):
    hops = []

    class Redirects(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            assert_public(newurl, allow_private)
            hops.append((code, newurl))
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    result = {"status": 0, "url": url, "headers": {}, "body": "", "hops": hops, "error": ""}
    try:
        assert_public(url, allow_private)
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.5"})
        try:
            resp = urllib.request.build_opener(Redirects).open(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            resp = e
        with resp:
            raw = resp.read(MAX_BYTES)
            charset = resp.headers.get_content_charset() or "utf-8"
            try:
                body = raw.decode(charset, "replace")
            except LookupError:
                body = raw.decode("utf-8", "replace")
            result.update(status=resp.status, url=resp.geturl(), body=body,
                          headers={k.lower(): v for k, v in resp.headers.items()})
    except (OSError, ValueError) as e:
        result["error"] = str(e)
    return result


def norm(url):
    p = urlsplit(urldefrag(url)[0])
    return p._replace(scheme=p.scheme.lower(), netloc=p.netloc.lower(), path=p.path or "/").geturl()


def host(url):
    h = (urlsplit(url).netloc or "").lower()
    return h[4:] if h.startswith("www.") else h


def schema_types(node):
    if isinstance(node, list):
        return [t for n in node for t in schema_types(n)]
    if isinstance(node, dict):
        own = node.get("@type", [])
        own = own if isinstance(own, list) else [own]
        return own + [t for v in node.values() if isinstance(v, (dict, list)) for t in schema_types(v)]
    return []


def analyse(url, body, headers=None):
    """Return (facts, findings, internal_links) for one HTML document."""
    p = Page(url)
    p.feed(body)
    p.close()
    found = []

    def add(sev, issue, evidence, fix):
        found.append({"severity": sev, "url": url, "issue": issue, "evidence": str(evidence)[:300], "fix": fix})

    robots = ", ".join(filter(None, [p.meta.get("robots"), p.meta.get("googlebot"),
                                     (headers or {}).get("x-robots-tag")])).lower()
    if re.search(r"\b(noindex|none)\b", robots):
        add("high", "Page is set to noindex", robots, "Remove noindex if this page should rank.")

    title = p.titles[0] if p.titles else ""
    if not title:
        add("high", "Missing title", "no <title> text", "Write a unique title that leads with the main topic.")
    elif len(title) > 65:
        add("low", "Title may be cut off in results", f"{len(title)} chars: {title}", "Put the key phrase in the first 50-60 characters.")
    desc = p.meta.get("description", "")
    if not desc:
        add("medium", "Missing meta description", "none", "Write a specific summary with a reason to click.")
    if not any(p.h1s):
        add("medium", "Missing H1", "no H1 text", "Add one H1 that states the page topic.")
    elif len(p.h1s) > 1:
        add("low", "Multiple H1s", p.h1s[:5], "Not a ranking penalty; keep one if the others are layout text.")

    if len(set(p.canonicals)) > 1:
        add("high", "Conflicting canonicals", p.canonicals, "Keep one canonical. Two SEO plugins is a common cause.")
    elif not p.canonicals:
        add("low", "No canonical tag", "none", "Add a self-referencing canonical.")
    elif norm(p.canonicals[0]) != norm(url):
        add("medium", "Canonical points to another URL", p.canonicals[0], "Confirm this is intended; if not, make it self-referencing.")

    if "viewport" not in p.meta:
        add("high", "No mobile viewport", "none", 'Add <meta name="viewport" content="width=device-width, initial-scale=1">.')
    if not p.lang:
        add("low", "No lang on <html>", "none", 'Set lang, e.g. "en" or "ar" (add dir="rtl" for Arabic and Urdu).')
    if p.images_no_alt:
        add("medium", "Images without an alt attribute", f"{len(p.images_no_alt)}/{p.images}: {p.images_no_alt[:3]}",
            'Describe the image; use alt="" only for decoration.')
    if url.startswith("https://") and p.insecure:
        add("medium", "Insecure http:// resources", p.insecure[:3], "Load them over https.")
    if p.hreflang and norm(url) not in {norm(u) for u in p.hreflang.values()}:
        add("medium", "hreflang has no self-reference", p.hreflang, "List every version including this page, with return links.")

    types = []
    for block in p.jsonld:
        try:
            types += [t for t in schema_types(json.loads(block)) if isinstance(t, str)]
        except ValueError as e:
            add("high", "Invalid JSON-LD", f"{e}: {block.strip()[:120]}", "Fix the JSON syntax; the whole block is ignored.")
    retired = sorted(RETIRED_RICH_RESULTS & set(types))
    if retired:
        add("low", "Schema type no longer earns a Google rich result", retired, "Safe to keep if it matches visible content. Do not expect a rich result.")
    if p.words < 50 and p.scripts > 5:
        add("medium", "Content may need JavaScript to appear", f"{p.words} words, {p.scripts} scripts in raw HTML",
            "Compare with the rendered HTML in Search Console URL Inspection.")

    internal, external = set(), 0
    for href in p.links:
        try:
            full = norm(urljoin(p.base, href))
            if not full.startswith(("http://", "https://")):
                continue
            if host(full) == host(url):
                internal.add(full)
            else:
                external += 1
        except ValueError:
            add("low", "Malformed link", href, "Fix the href.")
    facts = {"url": url, "title": title, "description": desc, "h1": p.h1s, "canonical": p.canonicals,
             "robots": robots, "lang": p.lang, "hreflang": p.hreflang, "schema": sorted(set(types)),
             "words": p.words, "images": p.images, "internal_links": len(internal), "external_links": external}
    return facts, found, internal


def site_files(start, allow_private):
    """Read robots.txt and confirm a sitemap exists."""
    root = "{0.scheme}://{0.netloc}".format(urlsplit(start))
    found = []

    def add(sev, url, issue, evidence, fix):
        found.append({"severity": sev, "url": url, "issue": issue, "evidence": evidence, "fix": fix})

    rp = urllib.robotparser.RobotFileParser()
    r = fetch(root + "/robots.txt", allow_private)
    if r["status"] >= 500 or r["error"]:
        add("high", root + "/robots.txt", "robots.txt could not be read", r["error"] or f"HTTP {r['status']}",
            "Return 200 or 404. Google can pause crawling on server errors.")
    text = r["body"] if r["status"] == 200 and "<html" not in r["body"][:500].lower() else ""
    rp.parse(text.splitlines())
    maps = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", text)
    for sm in maps or [root + "/sitemap.xml", root + "/sitemap_index.xml"]:
        s = fetch(sm, allow_private)
        if s["status"] == 200 and re.search(r"<(urlset|sitemapindex)\b", s["body"][:5000]):
            break
    else:
        add("medium", root, "No working XML sitemap found", ", ".join(maps) or "/sitemap.xml, /sitemap_index.xml",
            "Publish a sitemap, list it in robots.txt and submit it in Search Console.")
    return rp, found


def run(start, limit=1, allow_private=False, delay=0.5):
    start = norm(start)
    probe = fetch(start, allow_private)
    if probe["error"]:  # our connection failed, which proves nothing about the site
        raise SystemExit(f"Could not connect to {start}: {probe['error']}\n"
                         "This is not an SEO finding. Check the URL and network access, or use --html with saved source.")
    rp, findings = site_files(start, allow_private)
    pages, seen, queue = [], {start}, deque([(start, "(start)")])
    by_title, by_desc, fetched = defaultdict(list), defaultdict(list), 0

    def add(sev, url, issue, evidence, fix):
        findings.append({"severity": sev, "url": url, "issue": issue, "evidence": evidence, "fix": fix})

    while queue and fetched < limit:
        url, source = queue.popleft()
        # ponytail: stdlib robotparser ignores * and $ wildcards. Confirm blocks in Search Console.
        if not rp.can_fetch("Googlebot", url):
            add("high" if url == start else "low", url, "Blocked by robots.txt", f"linked from {source}",
                "Allow it if it should rank. A blocked page cannot show Google its noindex.")
            continue
        if fetched:
            time.sleep(delay)
        fetched += 1
        r = fetch(url, allow_private)
        if r["error"] or r["status"] >= 400:
            if r["status"] in (401, 403, 429):
                add("medium", url, "Checker was refused", f"HTTP {r['status']}",
                    "Often bot protection, not an SEO fault. Test the page in Search Console URL Inspection.")
            else:
                add("high", url, "Page does not load", f"{r['error'] or 'HTTP %s' % r['status']}, linked from {source}",
                    "Restore it, redirect to the closest match, or fix the link.")
            continue
        if len(r["hops"]) > 1:
            add("medium", url, "Redirect chain", " -> ".join(f"{c} {u}" for c, u in r["hops"]), "Redirect straight to the final URL.")
        elif r["hops"] and url != start:
            add("low", url, "Internal link goes through a redirect", f"to {r['url']}, linked from {source}", "Link to the final URL.")
        final = norm(r["url"])
        if host(final) != host(start):
            if url == start:
                add("high", url, "Start URL redirects to another domain", final, "Run the check on the final domain.")
            continue
        if final != url and final in seen:
            continue
        seen.add(final)
        if "html" not in r["headers"].get("content-type", "text/html"):
            continue
        if final.startswith("http://"):
            add("high", final, "Page served without HTTPS", final, "Install a certificate and 301 all http URLs to https.")
        facts, found, links = analyse(final, r["body"], r["headers"])
        pages.append(facts)
        findings += found
        if "noindex" not in facts["robots"]:
            by_title[facts["title"]].append(final)
            by_desc[facts["description"]].append(final)
        for link in sorted(links):
            if link not in seen and not SKIP_EXT.search(urlsplit(link).path):
                seen.add(link)
                queue.append((link, final))
    for label, groups in (("title", by_title), ("meta description", by_desc)):
        for text, urls in groups.items():
            if text and len(urls) > 1:
                add("medium", urls[0], f"Duplicate {label}", f"{text[:100]} on {len(urls)} pages: {', '.join(urls[:5])}",
                    "Make each unique, or merge pages that target the same intent.")
    return pages, findings


def markdown(pages, findings):
    out = [f"# SEO check: {len(pages)} page(s), {len(findings)} finding(s)\n"]
    grouped = defaultdict(list)
    for f in findings:
        grouped[(ORDER[f["severity"]], f["severity"], f["issue"], f["fix"])].append(f)
    for (_, sev, issue, fix), items in sorted(grouped.items(), key=lambda kv: (kv[0][0], -len(kv[1]))):
        out.append(f"## [{sev.upper()}] {issue} ({len(items)})\nFix: {fix}")
        out += [f"- {i['url']} | {i['evidence']}" for i in items[:10]]
        if len(items) > 10:
            out.append(f"- ...and {len(items) - 10} more (use --json)")
        out.append("")
    out.append("## Pages")
    out += [f"- {p['url']} | title: {p['title'] or 'MISSING'} | words: {p['words']} | "
            f"schema: {', '.join(p['schema']) or 'none'} | internal links: {p['internal_links']}" for p in pages]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="On-page and technical SEO checker")
    ap.add_argument("url")
    ap.add_argument("--crawl", type=int, default=1, metavar="N", help="check up to N internal pages")
    ap.add_argument("--html", metavar="FILE", help="analyse saved page source; url is then its address")
    ap.add_argument("--delay", type=float, default=0.5, help="seconds between requests")
    ap.add_argument("--allow-private", action="store_true", help="allow localhost and LAN addresses")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    url = a.url if "://" in a.url else "https://" + a.url
    if a.html:
        with open(a.html, encoding="utf-8", errors="replace") as fh:
            facts, findings, _ = analyse(norm(url), fh.read())
        pages = [facts]
    else:
        pages, findings = run(url, max(1, a.crawl), a.allow_private, max(0, a.delay))
    print(json.dumps({"pages": pages, "findings": findings}, indent=2, ensure_ascii=False) if a.json
          else markdown(pages, findings))
    return 0 if pages else 1


if __name__ == "__main__":
    sys.exit(main())
