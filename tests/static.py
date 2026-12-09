from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit
root=Path(__file__).resolve().parents[1]/'dist'; pages=list(root.rglob('*.html')); count=0
for path in pages:
 doc=BeautifulSoup(path.read_text(),'html.parser'); assert len(doc.select('h1'))==1,path
 assert doc.title and doc.select_one('meta[name=description]')
 if path.name == '404.html':
  assert doc.select_one('meta[name=robots]')['content'] == 'noindex'
 else:
  assert doc.select_one('link[rel=canonical]')
 for tag in doc.select('a[href],img[src],script[src],link[href]'):
  u=urlsplit(tag.get('href',tag.get('src','')))
  if u.scheme or u.netloc:continue
  if u.path.startswith('/'):
   target=root/u.path.lstrip('/'); target=target/'index.html' if target.is_dir() else target
  elif not u.path:target=path
  else:target=path.parent/u.path
  assert target.exists(),(path,target)
  if u.fragment and target.suffix=='.html':assert BeautifulSoup(target.read_text(),'html.parser').find(id=u.fragment),(path,u.fragment)
  count+=1
 for el in doc.select('input,textarea,select'):assert doc.find('label',attrs={'for':el['id']}),el
 for img in doc.select('img'):assert img.has_attr('alt') and img.has_attr('width') and img.has_attr('height')
print(f'{len(pages)} HTML pages, {count} local link/asset references, headings, labels and metadata passed.')
