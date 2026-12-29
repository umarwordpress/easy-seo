# On-page SEO

## Keyword and intent

1. List what the business sells and the problems customers describe in their own words.
2. Expand with Search Console queries, autocomplete, People Also Ask, competitor pages and any keyword tool available.
3. Search each main term in the target country and language. The current top 10 shows the intent Google rewards.
4. Match the format to it:

| Intent | Signals | Page |
|---|---|---|
| Informational | how, what, why, guide | Article or tutorial |
| Commercial | best, vs, review, top | Comparison or list |
| Transactional | buy, price, hire, service + city | Product, service or landing page |
| Navigational | brand name | Home, about or login page |

5. Group terms whose top results overlap heavily and target them with one page. Give different intents different pages.

Deliver a keyword map: `URL | primary term | supporting terms | intent | action (create, improve, merge, keep)`. Each primary term has exactly one URL.

**Cannibalisation** is two pages competing for the same intent, with Google switching between them. Two pages merely sharing a word is normal. Confirm in Search Console by filtering the query and opening Pages. Then merge with a 301, or separate their intents.

## Quick wins from Search Console

- **Positions 5-20 with good impressions:** compare the page with what ranks above it, fill the real gaps, add internal links.
- **High impressions, low CTR for the position:** rewrite the title and description. Check the live SERP first, because ads and AI Overviews also lower CTR.
- **Clicks falling year on year:** refresh, merge or retire.

## Page checklist

- **Title:** unique, key topic first, honest reason to click. About 50-60 characters shows in full; this is a display limit, not a ranking rule. Google may rewrite it.
- **Meta description:** specific benefit plus action, about 120-155 characters. Not a ranking factor, but it can win the click.
- **URL:** short and readable. Do not change a ranking URL just to make it prettier.
- **H1 and headings:** one clear topic, then sections in the order a reader needs them.
- **Opening:** answer the query in the first lines, then explain.
- **Images:** descriptive alt text, compressed WebP or AVIF, width and height set.
- **Call to action:** visible and matched to the intent.

There is no ideal word count or keyword density. Cover what the searcher needs and stop.

## Content quality

Ask what this page offers that the current top results do not. Good answers: first-hand results, original data, real photos, prices, a clear opinion, a worked example. If there is no answer, that is the main finding.

Check for a named author with real experience, contact and business details, sources for claims, and genuine update dates. Be strictest on health, finance, legal and safety topics. Never fabricate authors, credentials, reviews or case studies.

AI-assisted content is acceptable when it is accurate, reviewed and useful. Publishing many low-value pages to catch rankings is scaled content abuse under Google's spam policies, however it was written.

## Topic clusters and internal links

- One pillar page covers the broad topic; supporting pages cover specific questions.
- Supporting pages link up to the pillar, the pillar links down, and closely related pages link to each other.
- Use descriptive anchor text. Link to money pages from pages that already earn links or traffic.
- Every important page needs at least one crawlable `<a href>` link and should sit within about three clicks of home.

## Structured data

Use JSON-LD that matches visible content. Useful types: Organization, LocalBusiness (most specific subtype), Product with Offer, Article, BreadcrumbList, VideoObject, Event, JobPosting.

- **FAQPage** stopped earning Google rich results on 7 May 2026, and **HowTo** was retired earlier. Existing valid markup can stay. FAQ sections are still worth writing when customers ask those questions.
- Do not mark up self-written reviews about your own business; LocalBusiness and Organization pages are not eligible for self-serving review stars.
- Validate with Google's Rich Results Test and validator.schema.org.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "PAGE HEADLINE",
  "image": "https://example.com/image.jpg",
  "datePublished": "YYYY-MM-DD",
  "dateModified": "YYYY-MM-DD",
  "author": {"@type": "Person", "name": "REAL AUTHOR", "url": "https://example.com/about"},
  "publisher": {"@type": "Organization", "name": "BUSINESS NAME"}
}
</script>
```

## AI Overviews, AI Mode and AI assistants

Google's guidance is that normal SEO is how you appear in its AI features. The page must be indexed and eligible for a snippet.

**Worth doing:** original first-hand information, direct answers under clear headings, accurate current facts, consistent brand and author details, complete Business Profile or Merchant Center data.

**Not needed for Google:** llms.txt, special AI schema, cutting content into small chunks, or rewriting pages for bots. An llms.txt file neither helps nor harms Google visibility; other services may use it, so describe it as optional.

For other assistants, check robots.txt and any firewall for `OAI-SearchBot`, `PerplexityBot` and `Claude-SearchBot`. Blocking `GPTBot` or `Google-Extended` limits model use, not normal Google Search ranking. Let the owner decide.

Measure with Search Console's generative AI report where available, plus referral traffic. AI answers vary by run, so test a fixed prompt list several times and report the pattern, not one screenshot.
