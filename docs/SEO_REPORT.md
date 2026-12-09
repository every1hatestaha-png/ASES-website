# ASES SEO report

9 December 2026. Public HTTP and delivered markup review. No site or hosting changes were made.

| Check | Observed result |
| --- | --- |
| Production URLs | The six sitemap pages returned 200, with one H1, distinct titles and descriptions, self-canonicals, and no observed robots restriction. |
| Search files | `/robots.txt` allows crawling and points to `/sitemap.xml`. The sitemap returned 200 and lists the six existing production URLs. |
| Redirects | The tested HTTP homepage reached HTTPS. `/services` returned 308 to `/services/`. The managed proxy returned 403 for the www HTTPS tunnel, leaving the public hostname behavior unverified. Cloudflare Pages lists the apex and Pages project alias as its configured domains. |
| Alternate deployments | The project alias homepage returns 200, declares a self-canonical and lacks a robots restriction. The deployment-specific hostname returns 200 with `X-Robots-Tag: noindex`. The project alias is a duplicate indexability risk. Indexing of either alias is unverified. |
| Error handling | A non-existent public route returned a genuine 404. The error template references the Pages project alias in its canonical and social image. |
| Internal links | The crawl found no broken navigational routes or fragment targets. Four service inquiry links preserve the contact capability query while canonically resolving to the main contact page. |
| Social metadata | All six production pages reference `/assets/ases-logo.webp`, which returns 404. Preview rendering was unverified. |
| Structured data | The JSON-LD parsed across the six pages. It emits Organization, WebSite and WebPage nodes, plus four Service nodes on `/services/`. No LocalBusiness or BreadcrumbList nodes were observed. Structured-data eligibility and business facts beyond the site disclosures are unverified. |
| Service discovery | The four capabilities are sections on one services page. The sitemap and internal crawl exposed no dedicated service URLs or component detail URLs. |
| Main imagery | Inspected decorative image elements use empty alt text inside containers with labels that identify illustrations as stock. The brand accessible-name defect is tracked in `AUDIT.md`. |

Production sources
[Robots](https://arshadsonseng.com/robots.txt) · [Sitemap](https://arshadsonseng.com/sitemap.xml) · [Services](https://arshadsonseng.com/services/) · [Project alias](https://ases-website.pages.dev/) · [Deployment alias](https://1f18b060.ases-website.pages.dev/)

## Indexing verification

Search Console and Bing Webmaster Tools access was unavailable in this task. Actual indexing, coverage, impressions, and structured-data rich results remain unverified.

1. In Google Search Console, open the existing `arshadsonseng.com` property. If a property must be verified, have the site's authorized administrator perform verification through the organization's existing ownership process.
2. In Sitemaps, submit `https://arshadsonseng.com/sitemap.xml`. In URL Inspection, check the production homepage and each sitemap URL. Record the indexed status, Google-selected canonical and the live test result separately. Check the Pages alias if the available property allows it.
3. In Bing Webmaster Tools, open the verified site, submit the same sitemap and use URL Inspection for the same six URLs. Record crawl and indexing status separately.
4. After source changes, repeat the crawl and validate JSON-LD, render a preview and check chosen canonicals. Use genuine company details and substantive distinct service content before adding schema or pages.

[Google URL Inspection](https://support.google.com/webmasters/answer/9012289) · [Bing Webmaster Tools](https://www.bing.com/webmasters/)

## Recovery build

The candidate reinstates the social image, ships a favicon, emits local crawlable pages for the four verified service categories and includes them in the sitemap. The existing six canonical URLs and fragment targets stay available. The new pages have self-referential production canonicals, unique metadata, service data and visible breadcrumbs with BreadcrumbList schema. The custom 404 now has noindex without a self-canonical or social card. The Pages project-hostname duplicate remains a host-level decision. Search platform verification is still pending authorized property access.
