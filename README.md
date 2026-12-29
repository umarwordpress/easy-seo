# Easy SEO: a Claude skill for full SEO work

One skill for on-page, off-page, technical and local SEO. Give Claude a URL and get findings backed by evidence, sorted by priority, with fixes you can paste in.

Free, MIT licensed, no API key needed.

## What it covers

| Area | Includes |
|---|---|
| **On-page** | Keyword mapping, search intent, titles and metas, content quality, internal links, schema, AI Overviews |
| **Technical** | Crawling, indexing, redirects, Core Web Vitals, hreflang and Arabic RTL, migrations, traffic drops |
| **Off-page** | Backlink review, link gaps, outreach, digital PR, disavow decisions |
| **Local** | Google Business Profile, reviews, location pages, citations, bilingual Gulf markets |

## What makes it different

- **Evidence first.** Claude must show the URL and proof for each issue, and mark what it could not measure.
- **No made-up numbers.** Volume, traffic and backlinks come from your tools or are listed as not measured.
- **Current advice.** It knows FAQ rich results ended in May 2026 and that llms.txt does not affect Google rankings.
- **Built-in checker.** One Python file, standard library only.

## Install

**Claude Code**

```
/plugin marketplace add umarwordpress/easy-seo
/plugin install easy-seo@easy-seo
```

**Claude app:** download the `.skill` file from Releases and upload it where you manage your skills.

**Other agents:** copy `skills/easy-seo` into your agent's skills folder.

## Use

```
Do a full SEO audit of https://example.com. We sell safety training in Al Khobar.
Why did my organic traffic drop in October? Search Console export attached.
Rewrite the titles and metas on my service pages.
My clinic is not showing in Google Maps for "dentist near me". What is wrong?
```

## Run the checker on its own

```bash
python3 skills/easy-seo/scripts/seo_check.py https://example.com --crawl 30
```

Requires Python 3.9+. It follows robots.txt, waits between requests and refuses private network addresses. Add `--json` for raw data or `--html page.html` for saved source.

## Limits

The checker reads raw HTML. It does not run JavaScript, measure speed or see backlinks and rankings. Connect Search Console, PageSpeed Insights or a backlink tool for those.

## Contributing

Issues and pull requests are welcome. Run `python3 tests/test_seo_check.py` before you submit, and link an official source for any change to SEO advice.

## Author

**Umar Rajput**, web developer and SEO expert in Pakistan, working with clients in the GCC and remotely.

I design, build and grow websites, custom web apps and automations for small businesses: WordPress, Shopify, local SEO and AI automation.

- Website: [umarrajput.com](https://umarrajput.com)
- Hire me: [umarrajput.com/contact](https://www.umarrajput.com/contact)
- Email: [hi@umarrajput.com](mailto:hi@umarrajput.com)
- LinkedIn: [umarrajput1998](https://www.linkedin.com/in/umarrajput1998/)
- YouTube: [@umar_rajput98](https://www.youtube.com/@umar_rajput98)
- Instagram: [umar_rajput1998](https://www.instagram.com/umar_rajput1998)
- Facebook: [umar.rajput1998](https://www.facebook.com/umar.rajput1998)

If this skill helps you, star the repo so others can find it.

[MIT License](LICENSE)
