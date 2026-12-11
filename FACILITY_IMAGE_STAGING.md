# Facility image update staging

All 30 WebP files have been committed and their Git blob hashes match the supplied transfer manifest. Production release requires passing QA and confirmation of publication rights for illustrative casting images. AI-assisted imagery is visibly labelled. After asset transfer, run `python src/build.py`, `python tests/static.py`, `python tests/commercial.py`, `node --check public/assets/site.js`, and `python tests/browser.py`, then check the existing Cloudflare Pages project before merging. The current production branch is intentionally untouched.

Expected assets:
- `public/assets/facility/casting-foundry-1440.webp`
- `public/assets/facility/casting-foundry-480.webp`
- `public/assets/facility/casting-foundry-960.webp`
- `public/assets/facility/casting-ladle-1440.webp`
- `public/assets/facility/casting-ladle-480.webp`
- `public/assets/facility/casting-ladle-960.webp`
- `public/assets/facility/casting-pour-1440.webp`
- `public/assets/facility/casting-pour-480.webp`
- `public/assets/facility/casting-pour-960.webp`
- `public/assets/facility/cnc-lathe-enclosed-1440.webp`
- `public/assets/facility/cnc-lathe-enclosed-480.webp`
- `public/assets/facility/cnc-lathe-enclosed-960.webp`
- `public/assets/facility/cnc-lathe-front-1440.webp`
- `public/assets/facility/cnc-lathe-front-480.webp`
- `public/assets/facility/cnc-lathe-front-960.webp`
- `public/assets/facility/packed-components-1440.webp`
- `public/assets/facility/packed-components-480.webp`
- `public/assets/facility/packed-components-960.webp`
- `public/assets/facility/painting-shop-1440.webp`
- `public/assets/facility/painting-shop-480.webp`
- `public/assets/facility/painting-shop-960.webp`
- `public/assets/facility/workshop-components-1440.webp`
- `public/assets/facility/workshop-components-480.webp`
- `public/assets/facility/workshop-components-960.webp`
- `public/assets/facility/workshop-machining-row-1440.webp`
- `public/assets/facility/workshop-machining-row-480.webp`
- `public/assets/facility/workshop-machining-row-960.webp`
- `public/assets/facility/workshop-overview-1440.webp`
- `public/assets/facility/workshop-overview-480.webp`
- `public/assets/facility/workshop-overview-960.webp`
