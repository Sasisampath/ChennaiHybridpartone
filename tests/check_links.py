"""Non-mutating GET checks of all rendered external destinations (no application submissions)."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import urllib.request, concurrent.futures, json
ROOT=Path(__file__).resolve().parents[1]
class Links(HTMLParser):
 def __init__(self):super().__init__(); self.links={}
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='a' and a.get('href','').startswith('https://'):self.links[a['href']]=a.get('class','')
p=Links(); p.feed((ROOT/'index.html').read_text())
def check(t):
 url,category=t
 result={'url':url,'category':category}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=22) as r:
   result.update(status=r.status,resolvedUrl=r.url,contentType=r.headers.get('Content-Type'),bytes=len(r.read()))
 except Exception as exc:
  result['error']=str(exc)
 print(category, result.get('status',result.get('error')),url[:130],flush=True)
 return result
with concurrent.futures.ThreadPoolExecutor(max_workers=15) as e: results=list(e.map(check,p.links.items()))
(ROOT/'EXTERNAL-LINK-REPORT.json').write_text(json.dumps({'testedAt':'2026-12-18','method':'HTTP GET; no applications submitted; LinkedIn may require login; Maps results may require JS','links':results},indent=2))
