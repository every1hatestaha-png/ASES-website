# Cloudflare sitemap source

The `ases-temporary-stock-images` Worker handles `arshadsonseng.com/*`. Version 7 generated a sitemap from its six-entry HTML metadata table and served it before the request reached Pages. Its one-hour cache policy also allowed the generated response to outlive a deployment. The corrected GET and HEAD handler fetches the active Pages project's production sitemap at `https://ases-website.pages.dev/sitemap.xml`.

The fixed origin is outside the Worker route. Redirects are never followed. The subrequest bypasses caching and requests revalidation. The public response uses `application/xml; charset=utf-8`, `nosniff`, and `Cache-Control: no-store`. A non-200, redirected, or non-XML upstream response produces a non-cacheable 502. The response uses the upstream XML bytes and supplies its own headers. The canonical `robots.txt` reference, route mapping and unrelated Worker handlers are unchanged.

## Maintain and verify

- Edit crawlable route data in the Pages source and deploy its generated sitemap. Keep service and product URLs in the Pages generator. The Worker requires no route-list update for a content release.
- `ases-pages-sitemap.patch` is the focused diff from Worker version `a467d3ab-0fd0-4018-a883-271693b572f2`. Export the relevant Worker version and settings before making further changes. Apply the patch from an export directory that contains `worker.js`. Run the tests with `ASES_WORKER_SOURCE=/absolute/path/to/worker.js node --test docs/cloudflare/test-sitemap-worker.mjs`.
- Validate that the project hostname and the canonical domain serve byte-identical XML, that each sitemap URL resolves to its own canonical without `noindex`, and that `robots.txt` links to `https://arshadsonseng.com/sitemap.xml`. Check HEAD and the custom-domain response's cache headers.

## Rollback references

- Prior Worker version `a467d3ab-0fd0-4018-a883-271693b572f2`, production deployment `a528c698-ec63-4945-b884-02d01619aee7`.
- Prior stable Pages deployment `1f18b060-2ca3-4a57-8a38-6f9223fb7ff6`.
- Verified website source revision `788b64a4cce385383d50f76516f48ab3ca4d3800`. This correction only adds Worker maintenance documentation and tests to the repository.

## Generated metadata ownership

`ases-generated-metadata.patch` applies after the sitemap fix. Pages marks its generated content with `X-ASES-Content-Source: pages`. The Worker passes those origin responses through, so generated HTML owns titles, canonicals and structured data. Legacy builds keep their existing rewrite behavior. The sitemap branch and existing routing stay intact. Cloudflare Pages applies `noindex` to the public Pages hostname only. The canonical sitemap proxy does not forward that upstream header.
