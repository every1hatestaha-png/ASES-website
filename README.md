# Arshad Sons Engineering Solutions

Source for the ASES manufacturing website at https://arshadsonseng.com. The recovery baseline combines the uploaded archive's Python build and tests with the current production HTML, JavaScript, CSS, transparent SVG logo and local stock photos. The recovered public responses match the baseline build byte for byte. Security headers were reconstructed from the observed responses.

## Build and test

Python 3.10+ builds the production output into `dist/` without third-party dependencies.

```sh
python src/build.py
python -m http.server 3000 --directory dist
python -m pip install -r requirements-test.txt
node --check public/assets/site.js
python tests/static.py
python tests/browser.py
```

Browser tests use Chromium at `/usr/bin/chromium` by default. Set `CHROMIUM_PATH` to select a compatible binary. The test server uses Python's HTTP server, so Cloudflare redirects, error routing and response headers must also be verified on a Pages preview.

## Edit content and assets

- Use `src/pages/` for top-level pages and `src/templates/` for shared presentation.
- Use `src/metadata.json`, `src/organization.json`, and `src/services.json` for search metadata, published company facts, and service content.
- Maintain approved client assets from `src/clients.json` and the [logo review manifest](docs/CLIENT_LOGO_MANIFEST.md). Keep pending originals in the local ignored staging directory. Build the private review separately with `python src/build.py --review-client-logos`. Only deploy the regular `dist/` build to public Pages.
- To publish a catalogue entry in `src/products.json`, provide a unique lowercase `slug`, `name`, `category`, and `applications`. Optional strings include `material`, `dimensions`, `process` and public drawing reference `public_drawing_reference`. `specifications` maps public labels to public values. `image` takes a local `src` under `/assets/`, `alt`, `width`, and `height`. Only records with `approved_for_publication: true` are built. Keep confidential data outside this public repository.
- Keep original deployment stock-photo URLs and captions. Responsive replacements are in `public/_optimized/`. Give changed optimized images a new versioned filename because their current names are cached immutably. Update both `srcset` and `src` references.

## Deployment and rollback

The existing Cloudflare Pages project is `ases-website`. It uses direct uploads with `main` designated as production. Build first and upload `dist/` to a separate preview branch such as `ases-recovery-preview`. Test the preview hostname, content, security headers, SEO, and WhatsApp preparation before any production upload. No private attachments or direct RFQ submission are configured.

The rollback reference preceding this recovery is production deployment `1f18b060-2ca3-4a57-8a38-6f9223fb7ff6`. An authorized Pages maintainer can roll back to that deployment from the existing project's Deployments screen. See the QA report in `docs/` for release status.
