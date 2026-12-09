# ASES website audit

8 December 2026 · [Production website](https://arshadsonseng.com/)

## Scope and status

This is the pre-change production baseline. The workspace and ChatGPT Library mount exposed no source files. The matching connected GitHub repository, `every1hatestaha-png/ASES-website`, advertised no refs, and GitHub's commits API returned HTTP 409 with “Git Repository is empty.” Affected files below are deployed asset paths or HTML responses. Source filenames and configuration ownership require the source checkout.

Remediation, the source rollback point, project tests, and the production build are pending. No application or deployment changes were made. The browser and HTTP audits exercised the publicly delivered site. No quote or message was sent.

## Verified findings

| ID | Severity | Affected files or responses | Evidence and proposed fix |
| --- | --- | --- | --- |
| ASES-01 | Medium | All six HTML routes, shared header | The brand link has visible text “ASES ENGINEERING SOLUTIONS” and accessible name “ASES homepage.” axe flagged `label-content-name-mismatch` with serious impact. Let the visible text supply the name or include the full visible label in the accessible name. Verify the result with axe and the accessibility tree. |
| ASES-02 | Medium | All six HTML heads, `/assets/ases-logo.webp` | Every indexable route references this URL as `og:image`, and the URL returns HTTP 404. Publish the intended PNG or WebP or update the shared head to a supported, existing raster asset. Check HTTP 200, MIME type and link previews. |
| ASES-03 | Medium | Homepage, `/assets/site.css`, `/assets/site.js` | Chromium recorded homepage layout-shift entries of 0.287 at 320 px and 0.321 at 768 px on repeat runs. Shift attribution included the main element, hero media and brand. Lighthouse recorded zero on its separate runs. Trace the initial mobile navigation state and header height during deferred script execution. Preserve no-JavaScript links while reserving stable space for the enhanced header. Verify with cold loads under multiple network timings. |
| ASES-04 | Medium | All six HTML responses, Cloudflare analytics and response policy | Chromium reports that `script-src 'self'` blocks an injected Cloudflare Insights beacon. Confirm whether analytics is intended. Turn off the injection if unused, or explicitly authorize the minimum script and connection origins if required. Verify console and analytics behavior after deployment. |
| ASES-05 | Medium | Homepage hero markup, `/__ases-stock/*.jpg` | Lighthouse measured a 674 KiB homepage transfer and estimated image savings of 407 KiB mobile and 396 KiB desktop. The mobile LCP hero JPEG is eager and discoverable, with no high-priority hint. Add responsive image sizes and modern encoded variants of the existing photos, and prioritize the homepage LCP image. Keep proportions and verify both visuals and transfer size. |
| ASES-06 | Low | Shared HTML head, `/favicon.ico` | Chromium's default favicon request returned HTTP 404 and appeared in Lighthouse's console audit. Add a valid favicon and reference it from the shared head. |
| ASES-07 | Low | Custom 404 HTML response | The page correctly responds with HTTP 404. Its canonical and social image reference the `ases-website.pages.dev` deployment hostname. Omit canonical and social metadata from the error template and preserve the 404 status. |
| ASES-08 | Low | HTTPS responses and hosting configuration | Tested HTTPS responses omitted `Strict-Transport-Security`. The HTTP homepage reached the HTTPS homepage. Verify production hostname coverage and configure HSTS on the intended host once HTTPS behavior is confirmed. |
| ASES-09 | Low | Shared HTML, `/assets/site.js` | Business phone and WhatsApp destination are emitted in HTML and independently hardcoded in the quote script. A future update could leave one path dialing a different number. Source these from the same site configuration or pass the already-rendered destination to the script. Use the current contact details. |
| ASES-10 | Low | `/__ases-stock/v1.css`, `/__ases-stock/*.jpg`, asset cache configuration | The stock stylesheet is fetched through a second render-blocking stylesheet request. Stock CSS has a one-hour TTL and stock JPEGs have a one-day TTL. Where source and deployment ownership allow, combine the stock rules with the shared stylesheet and apply long cache lifetimes to content-versioned assets. Keep legacy asset URLs available where appropriate. |
| ASES-11 | Low | `/assets/site.css`, six public routes and custom 404 | The deployed stylesheet defines `.media-index` and `.cross`, but neither class appears in the seven examined HTML responses or gets created by the shared script. Check source references and conditional templates before removing the unused placeholder styles. |
| ASES-12 | Low | `/contact/`, `/assets/site.js`, response CSP | The no-JavaScript variant exposes both a direct WhatsApp link and an active quote submit button. Submitting a valid synthetic form did not complete in the browser and the stated policy prohibits native form submission. Make the form available only after its handler is attached and keep the direct contact control available as a fallback. |

## Baseline

### Lighthouse homepage

Lighthouse 13.7.0, one successful lab run per preset. Initial runs stopped at Chromium's certificate trust error in the managed environment. Browser measurements used an audit-session-only certificate override after normal HTTPS verification with curl succeeded. The scores do not establish field performance or accessibility conformance.

| Preset | Performance | Accessibility | Best practices | SEO | LCP | TBT | CLS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mobile | 97 | 100 | 92 | 100 | 2.36 s | 0 ms | 0 |
| Desktop | 100 | 100 | 92 | 100 | 0.6 s | 0 ms | 0 |

The accessible-name rule appears in Lighthouse diagnostics even with the category score of 100. Independent axe results identify the affected selector as `.brand`.

### Routing, SEO and headers

- The six canonical routes `/`, `/services/`, `/products/`, `/facilities/`, `/about/` and `/contact/` returned HTTP 200 with distinct titles, one H1 each and self-canonicals.
- The internal crawl found no broken navigational links or linked fragment targets. Robots and sitemap returned HTTP 200. The sitemap lists those same six routes. Four capability query links returned HTTP 200 and canonically resolve to the contact page.
- `/services` redirects to `/services/` with HTTP 308. An unknown path returned HTTP 404. The managed proxy denied the request to the www hostname, leaving public www behavior unverified.
- Production HTML responses include a content security policy, framing protection, a referrer policy, a permissions policy and MIME sniffing protection.

### Browser and quote workflow

- Chromium 156, Playwright 1.65.2 and axe-core 4.14.1 completed all 30 route and viewport combinations at 320, 390, 768, 1024 and 1440 CSS pixels. The brand finding appeared in all 30 runs. Keyboard Enter opened the disclosure and Escape closed it in all 18 mobile combinations. No horizontal page overflow or completed broken inline images appeared in the observed route runs.
- With JavaScript enabled, the quote page prefilled Fabrication from the capability query. Native validation rejected empty required fields, valid synthetic data generated the expected WhatsApp message, and editing cleared the generated link. The generated link was inspected locally.
- The direct WhatsApp link returned a redirect to the WhatsApp endpoint. Both facilities map links reached a Google traffic challenge in this environment. Map pin accuracy and telephone delivery remain unverified.

## Source review and verification pending

Source architecture, component duplication, unused code and dependencies, package vulnerabilities, repository test coverage, build configuration, deployment source and environment configuration remain unverified. The deployed header and footer repeat across pages. Their generated markup alone cannot establish duplication in the source. A full assistive-technology review, field performance, third-party destination behavior and cross-browser compatibility also remain pending.

Once the source is available, record its revision and preserve the initial worktree state, map each finding to its source files, and run the repository's checks and production build. Retest public routes, metadata, menu keyboard behavior, and the quote flow against the resulting build.

## 9 December 2026 source and deployment follow-up

GitHub still reports HTTP 409 for the commits endpoint. The current environment exposes the master brief, the audit and test evidence. The Library and shared downloads mounts contain no source archive. Cloudflare's read-only Pages API confirms project `ases-website` has a null source integration and uses direct uploads. The latest and current production deployment are both `1f18b060-2ca3-4a57-8a38-6f9223fb7ff6`, from 4 December 2026, with branch label `main`, trigger `ad_hoc` and an empty commit hash. The inspected deployment history also lacks commit hashes. The deployment identifier is the production rollback reference. Staged source fixes and a Git rollback point require the original project.

### Priorities and acceptance criteria

P0 means a site outage, sensitive data disclosure or a similarly critical incident. No P0 was verified in the tested public surface. P1 covers significant visitor-facing defects. P2 covers lower-impact defects and maintainability.

| Finding | Priority | Acceptance criteria | Status |
| --- | --- | --- | --- |
| ASES-01 | P1 | The brand link's accessible name includes its visible words, and the axe rule passes on all page templates. | Open |
| ASES-02 | P1 | Each indexable page's social preview URL serves a valid raster image with HTTP 200. | Open |
| ASES-03 | P1 | Cold mobile loads and throttled runs keep the layout stable through nav initialization. Menu and no-JS navigation remain usable. | Open |
| ASES-04 | P1 | Browser console shows no blocked analytics beacon. If analytics is approved and enabled, its requests and intended events succeed without personal fields. | Open |
| ASES-05 | P1 | The same imagery is delivered at suitable sizes and formats. Repeat equivalent lab tests and compare transfer and LCP. | Open |
| ASES-06 | P2 | Current routes reference a valid favicon with HTTP 200 and no favicon console error. | Open |
| ASES-07 | P2 | Unknown routes retain HTTP 404 with no indexed metadata that points to the deployment host. | Open |
| ASES-08 | P2 | Validate intended host scope and HTTPS first. Confirm the approved HSTS policy on production responses. | Open |
| ASES-09 | P2 | Published contact links and generated WhatsApp destination derive from one source and retain the verified number. | Open |
| ASES-10 | P2 | Stock styling and cache policy are reviewed in their owning layer. Versioned images can be cached long term and rendered without visual regressions. | Open |
| ASES-11 | P2 | Source search and rerendering verify the placeholder styles are unreferenced before removal. | Open |
| ASES-12 | P2 | The disabled-script contact experience exposes a usable direct link and no dead prepare control. | Open |

| Finding | Priority | Affected response | Evidence | Proposed fix and acceptance criteria |
| --- | --- | --- | --- | --- |
| ASES-13 | P1 | Project alias `ases-website.pages.dev` | The 9 December homepage GET returned 200 with a self-canonical and no `X-Robots-Tag` or robots meta. The deployment-specific alias sent `X-Robots-Tag: noindex`. | Review and approve an alias-specific permanent redirect to the production domain with matching paths and query strings, or configure an alias-specific `noindex` and production canonical. Verify all three host variants and preserve custom-domain routing. |

### Confirmed cause of mobile header shift

In a Chromium run that paused only `/assets/site.js`, the 390 px header rendered at 381.34 px with the navigation expanded. When the deferred script added the root `.js` class, the navigation became hidden and the header shrank to 73 px. The main content moved up by 308.34 px. At 1440 px, the header stayed at 83 px. ASES-03 can now be reproduced independently of image loading. Use a stable initial disclosure that preserves mobile navigation if the deferred script fails. Verify the header size and disclosure at slow speeds and with JavaScript disabled. [Production homepage](https://arshadsonseng.com/)

## Source recovered and candidate fixes

The uploaded review archive used a static Python build. Its JavaScript exactly matched production, while deployment HTML, CSS, branding, image delivery and metadata differed. Commit `30ce155` established the byte-for-byte public baseline in the formerly empty repository. The recovery branch retains the observed response policy and current visual assets, phone number, canonical domain, legacy routes and WhatsApp behavior.

- ASES-01 and ASES-03 are fixed by the explicit brand text and native mobile navigation. At 390 px the header holds at 73 px with normal, disabled and blocked JavaScript.
- ASES-02 and ASES-06 are fixed with a raster social preview and favicon verified against the latest transparent logo.
- ASES-05 is addressed with width-based local WebP sources and high hero priority. Legacy JPEG paths are retained.
- ASES-07, ASES-09, ASES-10, ASES-11 and ASES-12 are addressed in the recovery build through 404 metadata, shared contact data, image styles and cache controls, removal of unused placeholder rules, and an active no-JavaScript contact fallback.
- ASES-04, ASES-08 and ASES-13 remain deployment or account policy items. The production analytics source and intended policy require confirmation. HSTS and the alias-specific redirect or index policy remain pending authorized host decisions.
