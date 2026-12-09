# ASES SEO release report

Released 9 December 2026 to https://arshadsonseng.com.

- Website commit `beb21d9e1265acb5fe6a8b6d33e906f282c11bcf`, verified on preview `6dad83ad-9f54-4114-9c6d-fc167d4a582a` and deployed as Pages production `ad744363-8859-4cd1-8676-07404bcf74bb`.
- Worker version 9 `dff0fb48-a59d-49a5-aa74-214009ecafaf`, deployed at 100%. It passes marked Pages responses through and retains the working sitemap proxy and legacy fallback. Previous production Pages deployment `e9299dd2-1e92-4975-8bbe-f550fc1e2f71` and Worker version `a849c255-19bd-471b-a9fa-943b460bc14d` remain available for rollback. The Git checkpoint is `97cb7202a1304439ed5bb3f482e2a49165bc12b8`.

## Verified on production

- Ten pages return HTTP 200 with unique titles and descriptions, self-canonicals and no `noindex`. HTML checks passed for heading count, metadata, entity links, visual and structured breadcrumbs, local navigation, the custom 404 and redirects.
- The project hostname and hashed preview send `X-Robots-Tag: noindex`. The canonical sitemap proxy excludes that host header. Pages and custom-domain sitemap bodies match exactly, with ten canonical entries and dated significant updates. Robots.txt references the canonical sitemap.
- Googlebot user-agent probes returned 200 on all ten pages without a visible challenge. Verified Googlebot traffic, Google-selected canonicals and actual index coverage still require Search Console or verified Cloudflare request evidence.
- The production browser loaded the existing Cloudflare beacon with HTTP 200 and submitted measurement to same-origin `/cdn-cgi/rum` with HTTP 204 on two tested pages. The CSP fixture permits the versioned beacon path and rejects other scripts on the same CDN. The release adds no quotation values, form tracking, new vendor, cookie or analytics sink.
- WhatsApp preparation, invalid input, capability prefill, validation, clearing on edit and the disabled-JavaScript fallback passed. No message was sent.

## Browser and Lighthouse results

Preview and production each passed 70 Chromium route-and-viewport combinations at seven widths. No axe failures, horizontal overflow, broken inline images, or layout-shift entries were observed. Production reported no console errors in the sweep. Lighthouse values are individual lab runs. The preview SEO score reflects its deliberate noindex setting.

| Environment | Preset | Performance | Accessibility | Best practices | SEO | LCP | CLS |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Prior live release | mobile | 99 | 100 | 92 | 100 | 1.96 s | 0.000 |
| Prior live release | desktop | 100 | 100 | 92 | 100 | 0.50 s | 0.000 |
| SEO preview | mobile | 100 | 100 | 100 | 69 | 1.47 s | 0.000 |
| SEO preview | desktop | 100 | 100 | 100 | 69 | 0.40 s | 0.000 |
| SEO production | mobile | 100 | 100 | 100 | 100 | 1.66 s | 0.000 |
| SEO production | desktop | 100 | 100 | 100 | 100 | 0.42 s | 0.000 |

## Search monitoring and remaining dependencies

No indexed URL, sitemap processing result or indexing submission could be confirmed without property access. No indexing requests were submitted. The Google Business Profile, official socials, verified factory images and business category and pin require owner review. No listings or backlinks were submitted. Keyword priorities use observed public suggestion signals, with no search-volume or difficulty estimates.

- Verify the ten URLs and sitemap in the existing Search Console property. Compare indexing, impressions, clicks, CTR, and average position after 7–14 days, then use rolling 28-day views by country, query and landing page.
- Use Cloudflare Web Analytics for landing-page and performance trends. It provides neither Google search queries nor a verified quote conversion count. Aggregate quote button and WhatsApp handoff counts require an approved event sink. Future events should carry an allowlisted action and page path without query strings, contact details or RFQ text, and distinguish a click from delivery.
- Keep the Worker and Pages artifacts paired for production rollback. After a rollback, repeat canonical-host sitemap byte parity, indexability, quote and header checks.

[Production](https://arshadsonseng.com/) · [Sitemap](https://arshadsonseng.com/sitemap.xml) · [Google indexing report](GOOGLE_INDEXING_REPORT.md)
