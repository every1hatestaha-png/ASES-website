# ASES technical SEO audit

Audit date 9 December 2026. Canonical host https://arshadsonseng.com.

| Finding | Evidence | Remedy |
| --- | --- | --- |
| Duplicate Pages hostname | The project hostname served the homepage with a 200, no robots exclusion and a canonical pointing to the apex. The hashed preview URL supplied `X-Robots-Tag: noindex`. | Set a host-scoped noindex on the public Pages hostname while preserving access for the sitemap Worker and keeping production crawlable. |
| Two metadata publishers | The custom-domain Worker synthesized titles and JSON-LD for six routes, independently of Pages. That could undo source SEO changes. | Tag generated responses and have the Worker return them directly. Stable fallback builds retain their previous behavior. |
| Service link intent | Homepage links reached service overview fragments, adding an extra step to dedicated pages. | Link from capability and product context to the four existing detail pages. Old fragment targets continue to work. |
| Incomplete structured identity | The generated Organization had locations and a phone number, but no verified logo node. Existing breadcrumb markup covered dedicated services only. | Add the approved logo to Organization, align Service IDs with detail URLs, and add visible and structured breadcrumbs to all non-home canonical pages. LocalBusiness and social URLs require verified location/profile details before adding richer claims. |
| Social previews | A valid WebP preview was already deployed. Its properties omitted dimensions, type, asset description and explicit Twitter metadata. | Add those properties and retain the current public image. |
| Blocked existing analytics | Chromium blocked the injected versioned Cloudflare script through `script-src 'self'`. Cloudflare reports an auto-installed Web Analytics configuration. | Add only the two supported beacon path forms to `script-src` and explicitly allow same-origin ingestion. No RFQ field or event instrumentation is included. |

The prior production mobile Lighthouse run recorded 99 performance, 100 desktop and CLS 0. The public homepage and sampled service returned HTTP 200 to normal and Googlebot user-agent checks. The Cloudflare Rulesets API listed managed normalization, free WAF and DDoS rules with no custom WAF ruleset in the returned zone list. Bot Fight Mode and browser JavaScript bot detection were disabled in the inspected configuration. A user-agent test checks an HTTP response and provides no proof of a verified Google crawler's treatment. See the indexing report for Google-side verification.

Stock illustrations retain a visible stock caption and an accessible name on the containing image role. Decorative empty image alt text inside that labeled role avoids duplicate announcements. Genuine factory and part assets should carry specific descriptions after approval. No thin location pages or unsupported capability claims were added.

The sitemap's ten canonical routes are stable. Significant edits made on 9 December are recorded as static per-page dates. Update a page's `lastmod` only for meaningful content, structured data or link changes.

[Google Search Essentials](https://developers.google.com/search/docs/essentials) · [Sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [Cloudflare Pages headers](https://developers.cloudflare.com/pages/configuration/headers/)
