"""Browser regression checks; requires Playwright and Chromium only for testing."""
from pathlib import Path
import json, os, re
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'companies.json').read_text())
URL=os.environ.get('PREVIEW_URL','http://127.0.0.1:8765')
expected=[c['name'] for c in D['companies']]
results={}
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,h in [(375,812),(390,844),(430,932),(768,1024),(1024,768),(1440,1000)]:
  page=browser.new_page(viewport={'width':w,'height':h}, device_scale_factor=1, is_mobile=w<641, has_touch=w<641)
  errors=[]; failures=[]; messages=[]
  page.on('pageerror',lambda error:errors.append(str(error)))
  page.on('requestfailed',lambda req:failures.append(req.url+' '+str(req.failure)))
  page.on('console',lambda msg:messages.append(msg.text) if msg.type=='error' else None)
  page.goto(URL,wait_until='networkidle')
  page.evaluate('Promise.all([...document.images].map(img=>img.decode().catch(()=>{})))')
  cards=page.locator('.company')
  assert cards.count()==7 and cards.evaluate_all('(cs)=>cs.map(c=>c.dataset.name)')==expected
  assert page.evaluate('document.documentElement.scrollWidth===innerWidth'), f'Horizontal overflow at {w}'
  assert page.locator('img').evaluate_all('(imgs)=>imgs.every(img=>img.complete && img.naturalWidth>0)')
  assert page.locator('.filters').is_visible()
  assert page.locator('.company:visible').count()==7
  assert page.locator('.grid').evaluate("x=>getComputedStyle(x).gridTemplateColumns.split(' ').length")== (1 if w<=640 else 2)
  if w in (390,1440):
   page.screenshot(path=str(ROOT/'screenshots'/('mobile-390.png' if w==390 else 'desktop-1440.png')),full_page=True)
   page.screenshot(path=str(ROOT/'screenshots'/('mobile-preview.png' if w==390 else 'desktop-preview.png')))
  page.get_by_role('button',name='Verified Hybrid').click()
  assert page.locator('.company:visible').evaluate_all('(cs)=>cs.map(c=>c.dataset.name)')==['Citi','PDI Technologies','Five9']
  page.locator('#location-filter').select_option('Taramani')
  assert page.locator('.company:visible').evaluate_all('(cs)=>cs.map(c=>c.dataset.name)')==['Citi','Five9']
  page.locator('#company-search').fill('five9')
  assert page.locator('.company:visible').count()==1
  page.locator('#company-search').fill('NO SUCH COMPANY')
  assert page.locator('#empty').is_visible() and page.locator('.company:visible').count()==0
  page.get_by_role('button',name='Clear filters').click()
  assert page.locator('.company:visible').count()==7
  page.get_by_role('button',name='Currently Hiring').click()
  assert page.locator('.company:visible').count()==7
  page.get_by_role('button',name='All Companies').click()
  for c in D['companies']:
   card=page.locator('.company[data-name='+json.dumps(c['name'])+']')
   assert card.count()==1, c['name']
   hr=card.locator('a.recruiter').get_attribute('href')
   assert 'linkedin.com' in urlparse(hr).netloc
   q=parse_qs(urlparse(hr).query)
   assert c['name'] in q['keywords'][0] and 'technical recruiter' in q['keywords'][0] and '106888327' in q['geoUrn'][0]
   maps=card.locator('a.maps').get_attribute('href')
   assert urlparse(maps).netloc=='www.google.com' and parse_qs(urlparse(maps).query)['query'][0]==c['mapQuery']
   assert card.locator('a.apply').get_attribute('href')==c['careers']
   assert card.locator('a.role-apply').count()==len(c['jobs'])
  page.locator('.more-roles summary').click()
  assert page.locator('.more-roles').get_attribute('open') is not None
  page.locator('.more-roles summary').click()
  page.evaluate('window.scrollTo(0,850)')
  assert abs(page.locator('.top').bounding_box()['y'])<1, 'sticky nav'
  assert not errors and not failures and not messages, (errors,failures,messages)
  results[str(w)]={'height':h,'cards':7,'columns':1 if w<=640 else 2,'no_overflow':True,'all_images_loaded':True,'filters_and_empty_state':True,'role_links_and_recruiter_maps_parameters':True,'sticky_nav':True,'console_errors':errors,'request_failures':failures}
  print(w,'PASS')
  page.close()
 browser.close()
(ROOT/'TEST-REPORT.json').write_text(json.dumps({'testedAt':'2026-12-18','browser':'Chromium','viewports':results},indent=2))
