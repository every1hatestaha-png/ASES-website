import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';
import test from 'node:test';

const workerPath = process.env.ASES_WORKER_SOURCE;
assert.ok(workerPath, 'Set ASES_WORKER_SOURCE to the patched Worker module');
const source = await readFile(resolve(workerPath), 'utf8');
const { default: worker } = await import('data:text/javascript;base64,' + Buffer.from(source).toString('base64'));
const base = 'https://arshadsonseng.com';
const origin = 'https://ases-website.pages.dev/sitemap.xml';
const robots = 'User-agent: *\nAllow: /\n\nSitemap: ' + base + '/sitemap.xml\n';

async function withFetch(stub, operation) {
  const original = globalThis.fetch;
  globalThis.fetch = stub;
  try {
    await operation();
  } finally {
    globalThis.fetch = original;
  }
}

test('serves the exact Pages bytes and forwards HEAD without a body', async () => {
  const xml = '<?xml version="1.0"?><urlset><url><loc>' + base + '/</loc></url></urlset>';
  for (const method of ['GET', 'HEAD']) {
    let requests = 0;
    await withFetch(async (url, options) => {
      requests++;
      assert.equal(url, origin);
      assert.deepEqual(options, {
        method, redirect: 'manual', cache: 'no-store',
        cf: { cacheTtlByStatus: { '100-599': -1 } },
      });
      return new Response(method === 'HEAD' ? null : xml, {
        headers: { 'Content-Type': 'application/xml; charset=utf-8', 'X-Robots-Tag': 'noindex' },
      });
    }, async () => {
      const result = await worker.fetch(new Request(base + '/sitemap.xml?ignored=yes', { method }));
      assert.equal(result.status, 200);
      assert.equal(result.headers.get('Content-Type'), 'application/xml; charset=utf-8');
      assert.equal(result.headers.get('Cache-Control'), 'no-store');
      assert.equal(result.headers.get('X-Content-Type-Options'), 'nosniff');
      assert.equal(result.headers.get('X-Robots-Tag'), null);
      assert.equal(await result.text(), method === 'HEAD' ? '' : xml);
    });
    assert.equal(requests, 1);
  }
});

test('rejects redirects, bad statuses, non-XML and failed fetches without caching them', async () => {
  const cases = [
    () => Response.redirect(base + '/sitemap.xml', 302),
    () => new Response('unavailable', { status: 404 }),
    () => new Response('<html>Not a sitemap</html>', { headers: { 'Content-Type': 'text/html' } }),
    () => { throw new TypeError('network failure'); },
  ];
  for (const upstream of cases) {
    let requests = 0;
    await withFetch(async () => {
      requests++;
      return upstream();
    }, async () => {
      const result = await worker.fetch(new Request(base + '/sitemap.xml'));
      assert.equal(result.status, 502);
      assert.equal(result.headers.get('Cache-Control'), 'no-store');
      assert.equal(await result.text(), 'Sitemap unavailable\n');
    });
    assert.equal(requests, 1);
  }
});

test('preserves robots, stock stylesheet, and non-sitemap passthrough behavior', async () => {
  const seen = [];
  await withFetch(async request => {
    seen.push(request);
    return new Response('redirect', { status: 308, headers: { Location: '/contact/' } });
  }, async () => {
    const robotsResult = await worker.fetch(new Request(base + '/robots.txt'));
    assert.equal(await robotsResult.text(), robots);
    assert.equal(robotsResult.headers.get('Cache-Control'), 'public, max-age=3600');
    const stylesheet = await worker.fetch(new Request(base + '/__ases-stock/v1.css'));
    assert.equal(stylesheet.headers.get('Cache-Control'), 'public, max-age=3600');
    assert.match(await stylesheet.text(), /\.ases-stock-photo/);
    const original = new Request(base + '/contact');
    const redirect = await worker.fetch(original);
    assert.equal(redirect.status, 308);
    assert.equal(redirect.headers.get('Location'), '/contact/');
    assert.deepEqual(seen, [original]);
  });
});
