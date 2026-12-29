# Technical SEO

Work in this order. A later step cannot help a page that fails an earlier one.

## 1. Crawling

- robots.txt returns 200 or 404, never 5xx, and does not block money pages, CSS or JavaScript.
- robots.txt controls crawling, not indexing. To remove a page, allow crawling and use `noindex`. A blocked page can never show Google its noindex.
- A firewall or CDN is not blocking Googlebot. Confirm with URL Inspection, not by faking the user agent.
- The XML sitemap lists only canonical, indexable, 200-status URLs and is submitted in Search Console.
- Crawl budget is a concern for very large or fast-changing sites. On a small site, look at quality and internal links instead.

## 2. Indexing

Use the Search Console Pages report and URL Inspection. The `site:` operator is only a rough check.

| Status | Usual meaning | Action |
|---|---|---|
| Excluded by noindex | Tag or header present | Remove if the page should rank |
| Crawled, currently not indexed | Google saw it and passed | Improve or merge the content, add internal links |
| Discovered, currently not indexed | Known but not crawled | Improve internal links, server speed, overall quality |
| Duplicate, Google chose different canonical | Signals conflict | Align canonical, links, sitemap and redirects |
| Soft 404 | Thin or empty page returning 200 | Add content, or return 404/410 |
| Page with redirect, Not found (404) | Often correct | Fix only if linked, in the sitemap or valuable |

Requesting indexing repeatedly does not fix a quality problem.

## 3. Duplicates and redirects

- One version of the site: https, www or non-www, one trailing slash style. Others 301 to it.
- Canonicals are self-referencing, absolute and point to 200 pages. A canonical is a hint; a 301 is stronger.
- Watch filters, parameters, tags, attachment pages and Shopify `/collections/x/products/y` links.
- Redirect each old URL to its closest match in one hop. Sending everything to the homepage is treated as a soft 404.

## 4. Rendering

Compare raw HTML with the rendered HTML in URL Inspection. Main content, links, canonical and robots tags should be in the server response. Links must be `<a href>`. Content that loads only after a click or scroll may never be seen.

## 5. Core Web Vitals

Good at the 75th percentile of real users, mobile and desktop separately:

| Metric | Good | Poor | First things to check |
|---|---|---|---|
| LCP | 2.5 s or less | over 4 s | Server response, hero image size, render-blocking CSS/JS. Never lazy-load the hero |
| INP | 200 ms or less | over 500 ms | Heavy scripts, tag managers, page builders, chat widgets |
| CLS | 0.1 or less | over 0.25 | Missing image sizes, late fonts, banners pushing content |

Use field data (Search Console, or the top section of PageSpeed Insights) to decide whether there is a problem and lab data to find the cause. A Lighthouse score is not a ranking factor. Relevance beats small speed gains, so do not spend a month moving 90 to 98.

**WordPress order of work:** hosting and page cache, hero image, unused plugins, delayed third-party scripts, then page builder output. Run one optimisation plugin, not three.

## 6. International and Arabic sites

- Give each language its own URL. Do not switch language by IP or cookie alone.
- hreflang lists every version including itself, uses valid codes (`ar-SA`, `en-SA`, `ar-QA`, `en`), adds `x-default`, and every link is returned by the other page.
- Each language version has a self-referencing canonical. Pointing the Arabic page's canonical at the English one removes it from results.
- Arabic and Urdu pages use `lang` plus `dir="rtl"`. Localise titles, metas, slugs, alt text and schema, not only body text.
- Research Arabic keywords separately. Gulf search terms often differ from a literal translation.

## 7. Security and experience

HTTPS everywhere, no mixed content, no hacked pages (check Security Issues and unexpected indexed URLs), no intrusive popups, no script that traps the back button. Google made back button hijacking a spam violation in 2026.

## Traffic drop diagnosis

1. **Confirm it is real.** Check tracking, then compare the same weekdays and the same period last year.
2. **Date it.** Line it up with site changes, migrations, plugin updates and the Google Search Status Dashboard.
3. **Split it** in Search Console by page, query, country, device and search type.

| Pattern | Likely cause | Next step |
|---|---|---|
| Clicks down, impressions and position steady | SERP layout or CTR | Look at the live SERP, rework titles |
| Impressions down, position steady | Lower demand | Google Trends, seasonality |
| Position down on some pages | Competition, intent shift, stale content | Compare with the pages that replaced you |
| Position down sitewide on an update date | Core or spam update | Honest quality review of the whole site |
| Sudden fall to near zero | noindex, robots.txt, hosting, manual action, hack | Check these within the hour |

4. State the cause, the evidence and how confident you are. Core update recovery usually takes months and may need a later update; a noindex fix can recover in days or weeks.

## Migration checklist

Before: crawl the old site, export top pages and linked URLs, map every URL one to one, save a baseline. Launch: 301s live, staging noindex and robots block removed, canonicals, sitemap, hreflang and internal links updated, tracking tested. After: check 404s and indexing daily for two weeks, and keep redirects for at least a year.
