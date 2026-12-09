# Google indexing verification

No authenticated Search Console property access was available during the 9 December 2026 audit. The public Search Console entry redirected to Google's About page. Ownership, verification state, Google-selected canonicals, submitted sitemap processing, discovered URLs, coverage, Core Web Vitals, security issues and manual actions are unverified. No indexing requests were submitted. Public crawlability is distinct from actual indexing.

| URL path on arshadsonseng.com | Intended Google status | Confirmed by Google |
| --- | --- | --- |
| / | Indexable, self-canonical | Unverified |
| /about/ | Indexable, self-canonical | Unverified |
| /contact/ | Indexable, self-canonical | Unverified |
| /facilities/ | Indexable, self-canonical | Unverified |
| /products/ | Indexable, self-canonical | Unverified |
| /services/ | Indexable, self-canonical | Unverified |
| /services/cnc-machining/ | Indexable, self-canonical | Unverified |
| /services/fabrication/ | Indexable, self-canonical | Unverified |
| /services/mechanical-works/ | Indexable, self-canonical | Unverified |
| /services/engineering-solutions/ | Indexable, self-canonical | Unverified |

## Owner checks in the existing property

1. Open Search Console and select the existing domain property `arshadsonseng.com`, or the existing canonical HTTPS URL-prefix property if that is the verified property already in use. In **Settings → Ownership verification**, confirm an owner is verified and the current account has the needed permission. Ask the verified owner for access if needed.
2. Under **Indexing → Sitemaps**, open the entry for `https://arshadsonseng.com/sitemap.xml` if present. Record status, last read and discovered URLs. If absent, submit that exact sitemap once. Record Google's result after processing.
3. Inspect all ten exact URLs. For each, record indexed status, last crawl, crawl allowed, page fetch, user-declared canonical and Google-selected canonical. Use **Test live URL** to check current fetch behavior. If an important eligible page needs recrawling, use **Request indexing** for the homepage or affected service URLs and record only the confirmed actions.
4. Review **Indexing → Pages**, **Settings → Crawl stats**, **Experience → Core Web Vitals**, and **Security & Manual Actions**. Check the reports for canonical conflicts, discovered/crawled-but-not-indexed pages, host status, security alerts and manual actions. Date-stamp exports or summaries.
5. If a verified Google inspection fails while ordinary requests succeed, correlate time, hostname, URL and response with Cloudflare Security Events. Validate a purported crawler using Google's published IP ranges or its forward/reverse DNS method before attributing a request to Google. Avoid broad WAF exceptions.
6. Recheck in 7–14 days. A successful sitemap is a discovery signal, and actual index coverage must still be measured per URL. Do not use the Google Indexing API for these pages.

[Search Console](https://search.google.com/search-console) · [URL Inspection help](https://support.google.com/webmasters/answer/9012289) · [Sitemaps report](https://support.google.com/webmasters/answer/7451001) · [Verifying Googlebot](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot)
