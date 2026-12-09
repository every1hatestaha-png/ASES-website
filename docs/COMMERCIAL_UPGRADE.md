# Commercial upgrade | preview candidate
Production must not be released until deployment and browser checks pass. This branch keeps the direct-upload Pages project and existing Worker unchanged.
## Editorial controls
src/commercial.json is intentionally empty. Add only approved public records; never add private drawings or drafts to this public repository.
- capabilities: keyed by service slug, each with approved_for_publication: true and specifications mapping of public label to confirmed value.
- industries, workflow, quality: approved_for_publication: true, title and description. Workflow list order is management-approved order.
- downloads: approved_for_publication: true, title, path under /assets/downloads/ ending in .pdf; place the final approved PDF in public/assets/downloads.
- profiles: approved_for_publication: true, platform (LinkedIn or Google Business Profile), genuine URL. Confirm ownership before entry.
- clients.json: existing seven names remain; optional logo object with approved_for_publication: true, source, permission, transparent: true, src under /assets/clients/, width and height. Visually verify transparency, authenticity and rights before publishing.
- products.json: existing explicit approval gate and unique slug retained, catalogue now includes application descriptions and individual pages use shared specifications display. Add only approved public entries and genuine images.
## RFQ
Both WhatsApp and email drafts are prepared locally; copy fallback supports long messages. No automatic send, tracking, storage, or attachments added. Customer privacy note describes the form behavior; management must approve broader retention/privacy policies.
## Backend decision
Cloudflare Email Sending supports verified destinations on Workers Free (Nov 24 2026 changelog). Confirm destination verification independently from existing forwarding aliases. Use a separately approved POST endpoint with server-side Turnstile verification, strict origin checks, request size and field validation, rate limiting, fixed recipient, safe text-only email and no logging of submitted values. Use secrets/bindings, not browser keys. Return acceptance only after provider accepts; do not promise inbox delivery. Preserve existing MX, forwarding, Worker routes, CSP and DNS. No backend enabled or test email sent. Management must confirm recipient, retention, access, consent wording and a test inbox before activation.
## Release
Run python src/build.py, python tests/static.py, python tests/commercial.py, node --check public/assets/site.js, python tests/browser.py. Verify preview only, noindex header, all generated routes, canonical, sitemap, logo contrast, RFQ states, keyboard accessibility and mobile layout. Check production baseline and Worker sitemap after approved release. Do not merge or deploy production until sign-off.
