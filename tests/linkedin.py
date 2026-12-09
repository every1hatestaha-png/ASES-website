"""Verify the built pages and existing contact options."""
from pathlib import Path
from bs4 import BeautifulSoup
import json
root=Path(__file__).resolve().parents[1]/"dist"
url="https://www.linkedin.com/company/147090677/"
pages=list(root.rglob("*.html"))
assert len(pages)==11
for path in pages:
    doc=BeautifulSoup(path.read_text(),"html.parser")
    links=doc.select(f'a[href="{url}"]')
    assert len(links)==(2 if path==root/"contact/index.html" else 1),path
    assert doc.select_one(f'footer a[href="{url}"]')
    for link in links:
        assert link["aria-label"]=="ASES on LinkedIn"
        assert link.select_one('svg[aria-hidden="true"]')
    if path.name!="404.html":
        org=next(x for x in json.loads(doc.select_one('script[type="application/ld+json"]').string)["@graph"] if x["@type"]=="Organization")
        assert org["sameAs"]==[url] and org["email"]=="info@arshadsonseng.com"
    assert doc.select_one('a[href="mailto:info@arshadsonseng.com"]')
    assert doc.select_one('a[href="mailto:contact@arshadsonseng.com"]')
    assert doc.select_one('a[href="https://wa.me/923151446111"]')
assert not (root/"_worker.js").exists() and not (root/"functions").exists()
print("11 footers, Contact link, accessible SVG icons, 10 Organization sameAs records, contact links and backend guard passed.")
