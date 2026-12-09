# ASES production recovery and QA

The source blocker described in the historical baseline below was resolved using the recovered archive and public deployment snapshot. The reconciled Git baseline is `30ce155` on `main`. The verified build is from `f6c5da0` on `ases-recovery-preview`.

## Ten-phase implementation review

| Phase | Delivered in the recovery | Remaining |
| --- | --- | --- |
| 1 · Engineering | Restored the editable static build, byte-verified the public baseline, committed separately, and implemented the feasible audit fixes. | Private deployment source and old account rules were unavailable. |
| 2 · UI and UX | Stable native mobile disclosure, keyboard and touch interactions, existing visual design, and appropriately sized imagery. | Physical-device and cross-browser coverage. |
| 3 · Homepage | Retained core hero, capabilities, products, facilities and quote actions. Added a balanced seven-company text portfolio. | Verified manufacturing workflow and QA process content. |
| 4 · Services and catalogue | Four indexed-ready service routes with breadcrumbs, existing service fragments, and an approved-only product generator. | Live component records and specifications need management verification. |
| 5 · RFQ | Local input validation, optional country/material/date, capability and product prefill, international phone guidance, privacy copy, and a direct WhatsApp fallback. | Approved private storage, email delivery, owned submission endpoint, abuse controls and reference IDs. |
| 6 · SEO | Repaired social assets and 404 metadata. Centralized canonical and schema generation, kept legacy URLs and expanded the sitemap. | Account-level alias decision and webmaster indexing evidence. |
| 7 · Credibility | Preserved existing verified public claims and labeled stock imagery, with an internal capability draft and case study intake template. | Original photography, documentary support for further claims, and clearance to publish the capability statement. |
| 8 · Performance, accessibility and security | Responsive WebP, hero request priority, stable menu, corrected accessible name, focus and reduced-motion checks, and cache/version headers. | Field performance, HSTS hostname policy and production analytics authorization. |
| 9 · Portfolio | Seven supplied company names render from one data file on the homepage and About page. | Independent identity verification and permission to use logos. |
| 10 · QA | Production build, existing and expanded tests, Cloudflare preview, HTTP parity and hosted browser verification. | Production promotion and production-domain post-release checks. |

## Current release state

Cloudflare preview deployment `eac054a7-8573-4232-8d1b-64365d5e2035` succeeded in the existing Pages project. The production deployment remains `1f18b060-2ca3-4a57-8a38-6f9223fb7ff6` and the project still lists the same custom domain. Preview DNS and project configuration were not changed. Cloudflare automatically emits `X-Robots-Tag: noindex` on preview pages served with 200 responses.

[Verified Cloudflare preview](https://eac054a7.ases-website.pages.dev/)

## Current verification

- Built the static production output and passed Python compilation, JavaScript syntax, 11 HTML pages and 345 local references.
- Matched all 46 hosted page and asset bodies to the build. Confirmed preview protection, static security headers, the custom HTTP 404, and the immutable policy on versioned images.
- Ran 70 hosted Chromium checks across ten routes at seven widths. No horizontal overflow, completed broken inline images, axe violations, console errors, or layout-shift entries were observed. Checked keyboard and emulated touch navigation.
- Measured 73 px before and after releasing the deferred script at 390 px. The desktop header remained at 83 px. Tested disabled JavaScript, reduced motion, skipped navigation, simulated network throttling and recovery with a missing image.
- Verified existing WhatsApp destination, prefill, validation, repeat preparation, invalidation after edits, no-JavaScript fallback, and the synthetic catalogue fixture. No actual RFQ was sent and no private data was entered.

[Before and after homepage screenshots](evidence/)

## Hosted Lighthouse comparison

Homepage lab runs using Lighthouse 13.7.0 and Chromium 156. Production is the 9 December audit baseline. The preview host intentionally prevents search indexing via its HTTP header. The browser trust override applied only to the managed test session. No field CWV was measured.

| Host | Preset | Performance | Accessibility | Best practices | SEO | LCP | TBT | CLS | Total transfer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Production baseline | Mobile | 80 | 100 | 92 | 100 | 2.46 s | 0 ms | 0.355 | 674 KiB |
| Cloudflare preview | Mobile | 100 | 100 | 100 | 69 | 1.48 s | 26 ms | 0.000 | 299 KiB |
| Production baseline | Desktop | 100 | 100 | 92 | 100 | 0.59 s | 0 ms | 0.000 | 674 KiB |
| Cloudflare preview | Desktop | 100 | 100 | 100 | 69 | 0.39 s | 0 ms | 0.000 | 299 KiB |

## Historical audit baseline


9 December 2026. This report covers the feasible work from the ten-phase brief. The existing live deployment was tested. Source changes, build verification and release readiness remain blocked by missing source.

## Phase checklist

| Phase | Completed | Blocked or deferred |
| --- | --- | --- |
| 1 · Engineering | Updated `AUDIT.md` with 13 findings, P0/P1/P2 priorities where applicable, acceptance criteria, deployment provenance and a reproducible header diagnosis. | Checkout, Git snapshot, source remediation and project checks require the current working files. The confirmed GitHub repository is empty. |
| 2 · UI and UX | Tested seven viewport widths and captured two baseline screenshots. Checked disclosure behavior and layout overflow. | Design tokens, styling changes, after screenshots and physical-device checks. |
| 3 · Homepage | Compared the current homepage sequence with the brief. It already presents location, services, component overview, facilities and RFQ. The current production page has no client section or separately verified workflow. | Homepage changes and approved additional workflow, application and quality information. |
| 4 · Services and catalogue | Verified the existing four service sections, capability links and products overview. Documented requested data fields. | Implementing routes, breadcrumbs, reusable catalogue, or filtering needs source. Publishing technical specs or individual parts needs verification. |
| 5 · RFQ | Verified the existing WhatsApp preparation flow and no-JS fallback defect using synthetic data. | International form changes need source. Server-side submission, private files, delivery, email, rate limiting and reference IDs need configuration and approval. |
| 6 · SEO | Completed `SEO_REPORT.md` with live HTTP, metadata, host and schema evidence and Search Console/Bing verification procedures. | Source fixes, changes to alias behavior and webmaster dashboard access. |
| 7 · Credibility | Wrote `CONTENT_REQUIRED.md`, a case study intake template and `CAPABILITY_STATEMENT_DRAFT.md` from existing public business information. | Source integration, approved technical proof, original imagery and brochure publication. |
| 8 · Performance, accessibility and security | Repeated Lighthouse and axe, checked public headers, reproduced the deferred-script shift, and exercised reduced motion. | Source fixes, field data, analytics implementation and review of dependencies, account-level caching and private data flows. |
| 9 · Portfolio | Researched the seven names and prepared `CLIENT_LOGO_MANIFEST.md` with text-only candidates and one possible official identity match. | Legal-name confirmation, public name and logo permission, local asset integration and verified portfolio rendering. |
| 10 · QA | Ran repeatable production checks and saved browser, HTTP, Lighthouse and screenshot evidence. | Repository lint, type checking, tests, build and after-preview require the actual project. No changes were deployed. |

## Executed checks

| Result | Check and evidence |
| --- | --- |
| Passed | 42 out of 42 Chromium navigations returned 200 across six public routes at 320, 375, 390, 768, 1024, 1440 and 1920 CSS px. No horizontal body overflow or completed broken inline images in this sweep. |
| Passed | Keyboard open and Escape with restored focus, and emulated touch open/close on all 24 mobile combinations. The desktop navigation was visible in all 18 desktop combinations. |
| Passed | Keyboard skip link moved focus to main. Reduced-motion media preference disabled CTA transitions. The homepage CTA still led to Contact at 390 px with emulated network throttling and a deliberately aborted hero image. |
| Passed | Six XML sitemap pages, robots, existing service inquiry query links and internal fragment navigation checks. The custom error page returned 404 and rendered its heading. |
| Passed | Quotation capability prefill, empty required fields and invalid email validation, correct WhatsApp destination, one result after repeated preparation, and clearing stale results on edit. The no-JavaScript page exposes direct WhatsApp and primary navigation links. No production message was sent. |
| Failed | The no-JavaScript quote submit control is visible and CSP blocks it. |
| Failed | axe 4.14.1 found the same serious brand accessible-name mismatch in all 42 checks. Automated scans support a finding, with a manual assistive-technology review still pending. |
| Failed | The favicon and social image return 404. Chromium logs a CSP violation for the analytics script. The Pages project alias lacks duplicate-indexability controls on the verified homepage. |
| Failed | In the controlled deferred-script test, the 390 px header moved the main content up 308.34 px. A 1440 px run under the same script hold had no header height change. |
| Partial | The direct WhatsApp URL returned the expected redirect. Google challenged the Maps requests, leaving map pin and route verification pending. No phone call was placed. |
| Not run | Project commands, source regression tests, browsers other than Chromium, real devices, private RFQ endpoint tests, field Core Web Vitals and webmaster property inspection. No source or server-side RFQ endpoint was available for those checks. |

## Performance

Chromium 156, Playwright 1.65.2, axe 4.14.1 and Lighthouse 13.7.0 were used. The managed Chromium environment initially failed certificate trust. Audit browser runs allowed the certificate override only for that test process. Separate curl GETs succeeded with normal verification. Single Lighthouse lab runs were captured per preset per date. All measurements are from production, with no intervening release in the inspected Cloudflare deployment history.

| Date | Preset | Performance | Accessibility | Best practices | SEO | LCP | TBT | CLS |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 December 2026 | Mobile | 97 | 100 | 92 | 100 | 2.36 s | 0 ms | 0 |
| 8 December 2026 | Desktop | 100 | 100 | 92 | 100 | 0.60 s | 0 ms | 0 |
| 9 December 2026 | Mobile | 80 | 100 | 92 | 100 | 2.46 s | 0 ms | 0.355 |
| 9 December 2026 | Desktop | 100 | 100 | 92 | 100 | 0.59 s | 0 ms | 0 |

The second browser sweep independently measured individual homepage shifts of 0.287 at 320 px and 0.327 at 390 px. The newer Lighthouse mobile homepage transfer was 674 KiB. Lighthouse accessibility scores coexist with the separately observed accessible-name failure. The data does not establish real-user LCP, INP or CLS.

## Evidence and release

- Reusable live smoke checks and logs are under `work/phase-evidence/`. Set `ASES_BASE_URL` to test an authorized local preview with the responsive, RFQ or resilience scripts. The scripts use Chromium and locally installed Playwright and axe from `work/tooling/`.
- Baseline desktop and mobile screenshots are `work/phase-evidence/screenshots/baseline-1440.png` and `work/phase-evidence/screenshots/baseline-390.png`. No after state exists.
- The Cloudflare Pages API reported direct uploads and no linked repository. The active production deployment is `1f18b060-2ca3-4a57-8a38-6f9223fb7ff6`. Record this ID before any authorized release. No rollback action was needed. For a future release, verify the same ID in Workers & Pages → ases-website → Deployments and have an authorized maintainer select that prior production deployment for rollback if needed. After rollback, verify apex routes, headers and Contact. The live domain and project settings were left untouched.
- Once the original source and documented build output are available, create a source Git checkpoint and validate the output locally. In the existing Cloudflare Pages project's direct-upload workflow, select the preview environment, upload only that verified build output and rerun the report against the returned preview URL. Keep production promotion pending the test outcome and release approval.
- Neither the live-site tests nor the Cloudflare deployment record establish production readiness for the unimplemented changes. A complete source archive or a populated repository containing the existing project is required to resume.
