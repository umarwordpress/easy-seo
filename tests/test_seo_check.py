"""Run: python3 tests/test_seo_check.py"""
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "skills/easy-seo/scripts"))
import seo_check as s

HEAD = '<html lang="en"><head><meta name="viewport" content="width=device-width"><title>{t}</title>'
SITE = {
    "/": HEAD.format(t="Home") + '<meta name="description" content="d"><link rel="canonical" href="/">'
         '<script type="application/ld+json">{"@graph":[{"@type":"LocalBusiness"},{"@type":"FAQPage"}]}</script></head>'
         '<body><h1>Hi <b>there</b></h1><svg><title>icon</title></svg><img src="a.jpg"><img src="b.jpg" alt="">'
         '<a href="/dup">d</a><a href="/gone">g</a><a href="/hop1">r</a><a href="/private/x">p</a>'
         '<a href="/hidden">h</a><a href="http://[bad">m</a><a href="mailto:a@b.c">e</a></body></html>',
    "/dup": HEAD.format(t="Home") + '<script type="application/ld+json">{bad}</script></head><body></body></html>',
    "/end": HEAD.format(t="End") + "</head><body><h1>End</h1></body></html>",
    "/hidden": HEAD.format(t="Hidden") + '<meta name="robots" content="noindex"></head><body><h1>H</h1></body></html>',
    "/robots.txt": "User-agent: *\nDisallow: /private/\n",
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        hop = {"/hop1": "/hop2", "/hop2": "/end"}.get(self.path)
        body = SITE.get(self.path, "").encode()
        self.send_response(301 if hop else 200 if body else 404)
        if hop:
            self.send_header("Location", hop)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


srv = HTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
pages, findings = s.run(base, limit=20, allow_private=True, delay=0)
issues = {(f["issue"], f["url"].replace(base, "")) for f in findings}

for want in [
    ("Images without an alt attribute", "/"), ("Schema type no longer earns a Google rich result", "/"),
    ("Page does not load", "/gone"), ("Redirect chain", "/hop1"), ("Blocked by robots.txt", "/private/x"),
    ("Page is set to noindex", "/hidden"), ("Invalid JSON-LD", "/dup"), ("Missing H1", "/dup"),
    ("Duplicate title", "/"), ("Malformed link", "/"), ("No working XML sitemap found", ""),
]:
    assert want in issues, (want, issues)
assert ("Missing title", "/") not in issues
home = pages[0]
assert home["title"] == "Home" and home["h1"] == ["Hi there"], home
assert home["schema"] == ["FAQPage", "LocalBusiness"], home
assert "private address refused" in s.fetch(base)["error"], "SSRF guard must be on by default"
assert "private address refused" in s.fetch("http://169.254.169.254/")["error"]
assert s.markdown(pages, findings).index("[HIGH]") < s.markdown(pages, findings).index("[LOW]")
try:
    s.run(base)  # refused, so it must stop instead of reporting SEO faults
    raise AssertionError("connection failure was reported as findings")
except SystemExit as e:
    assert "not an SEO finding" in str(e)
srv.shutdown()
print("ok")
