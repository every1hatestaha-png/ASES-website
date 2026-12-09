# Arshad Sons Engineering Solutions

Editable source for https://arshadsonseng.com. The reconciled baseline uses the uploaded archive's static Python workflow and test suite with the currently deployed HTML, CSS, JavaScript, SVG logo and local stock images. Only publicly served files and observed headers were recovered. The original authoring repository and private deployment settings were unavailable.

Run `python src/build.py` from the repository root. The static site is generated into `dist/`. Run `python tests/static.py` with Beautiful Soup installed and `node --check public/assets/site.js`. The original browser check uses Python Playwright and Chromium.

Edit page HTML under `src/pages/`, per-route metadata under `src/heads/`, common header/footer under `src/templates/`, and CSS, scripts and assets under `public/`. Keep stock-image captions visible. Existing Cloudflare Pages project is `ases-website`, with `main` as the production branch and direct uploads. Use a distinct preview branch for verification.
