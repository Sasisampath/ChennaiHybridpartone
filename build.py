"""Generate a no-dependency, static company directory from companies.json."""
from pathlib import Path
from html import escape
from datetime import date
from urllib.parse import urlencode, quote, urlsplit
import json, os, mimetypes, base64, re

root = Path(__file__).resolve().parent
data = json.loads((root / 'companies.json').read_text())
companies = data['companies']
def e(s): return escape(str(s), quote=True)
def icon(path, size=16):
    return f'<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
pin = icon('<path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',14)
check = icon('<path d="m5 12 4 4L19 6"/>',13)
arrow = icon('<path d="M7 17 17 7M7 7h10v10"/>',14)
linkedin = re.search(r'<svg.*?</svg>',Path(root/'assets/linkedin-icon.svg').read_text(),re.S).group()
instagram = icon('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',20)
company_icon = icon('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M9 21v-4h6v4M8 7h.01M12 7h.01M16 7h.01M8 12h.01M12 12h.01M16 12h.01"/>')
calendar = icon('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/>')
info = icon('<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7h.01"/>',18)
search = icon('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4 4"/>',17)
def a(url,label,cls,aria=None):
    if urlsplit(url).scheme != 'https': raise ValueError('External links must use HTTPS: '+url)
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener noreferrer"'+(f' aria-label="{e(aria)}"' if aria else '')+f'>{label}</a>'
def role(j, name):
    model = ('Hybrid ✓ · ' + j['workModel'].removeprefix('Hybrid; ')) if j['hybrid'] else j['workModel']
    return f'''<li class="role"><div class="role-info">{a(j['url'],e(j['title']),'role-title',j['title']+' at '+name+' – view official posting')}<p class="role-meta">{e(j['experience'])} · {e(j['location'])}</p><p class="role-model{' hybrid' if j['hybrid'] else ''}">{e(model)}</p></div>{a(j['applyUrl'],'Apply '+arrow,'role-apply','Apply for '+j['title']+' at '+name)}</li>'''
assert len(companies)==7
date_display = date.fromisoformat(data['verifiedAt']).strftime('%d %b %Y').lstrip('0')
cards=[]
for i,c in enumerate(companies,1):
    name=c['name']; jobs=c['jobs']; hybrid=any(j['hybrid'] for j in jobs); hiring=bool(jobs)
    assert (root/'assets'/'logos'/c['logo']).is_file()
    hr='https://www.linkedin.com/search/results/people/?'+urlencode({'keywords':f'"{name}" AND ("talent acquisition" OR "HR recruiter" OR "technical recruiter" OR recruiter OR "human resources")','geoUrn':'["106888327"]'},quote_via=quote)
    maps='https://www.google.com/maps/search/?'+urlencode({'api':1,'query':c['mapQuery']},quote_via=quote)
    status1='Currently Hiring ✓' if hiring else 'Check Careers'
    status2='Hybrid ✓' if hybrid else 'Work Model Not Confirmed'
    if jobs and all(j['workModel'].startswith('On-site') for j in jobs): status2='On-site · listed role'
    first_roles=''.join(role(j,name) for j in jobs[:2])
    more=f'<details class="more-roles"><summary>View {len(jobs)-2} more verified roles</summary><ul class="role-list">{"".join(role(j,name) for j in jobs[2:])}</ul></details>' if len(jobs)>2 else ''
    roles=f'<ul class="role-list">{first_roles}</ul>{more}' if jobs else '<p class="description">No active Chennai technology vacancy verified. Check the official careers portal.</p>'
    cards.append(f'''<article class="company" data-name="{e(name)}" data-location="{e(c['location'])}" data-hybrid="{str(hybrid).lower()}" data-hiring="{str(hiring).lower()}" aria-labelledby="company-{i}">
    <div class="card-top"><span class="number" aria-hidden="true">{i:02d}</span><span class="location">{pin} {e(c['location'])}, Chennai</span></div>
    <div class="identity"><div class="logo-tile{' fidelity' if c.get('logoBackground') else ''}"><img src="assets/logos/{e(c['logo'])}" alt="{e(name)} logo" width="60" height="42" decoding="async"></div><div class="identity-text"><h2 id="company-{i}">{a(c['website'],e(name)+arrow,'company-name',name+' official website')}</h2><span class="category">{e(c['industry'])}</span></div></div>
    <p class="description">{e(c['description'])}</p>
    <div class="statuses"><span class="status{' hiring' if hiring else ''}">{status1}</span><span class="status{' verified' if hybrid else ''}">{status2}</span></div>
    <div class="office"><p class="campus"><strong>Office:</strong> {e(c['office'])}</p><p class="office-note">{e(c['officeNote'])}</p>{a(maps,pin+' View office on Google Maps '+arrow,'maps','View '+name+' Chennai office on Google Maps')}</div>
    <section class="roles" aria-label="Verified technology vacancies at {e(name)}"><p class="role-heading"><span>Verified technology roles</span><small>{len(jobs)} listed</small></p>{roles}</section>
    <div class="actions">{a(c['careers'],'Explore Careers '+arrow,'apply','Explore official careers at '+name)}<p class="destination">Official careers portal</p>{a(hr,linkedin+' Find HR on LinkedIn '+arrow,'recruiter','Find HR and technical recruiters at '+name+' in Chennai on LinkedIn')}</div>
    <p class="verification"><time datetime="{data['verifiedAt']}">Verified {date_display}</time>{a(c['officeSources'][0],'Office source '+arrow,'source-link','Office evidence for '+name)}</p>
    </article>''')
base=os.environ.get('SITE_URL','').rstrip('/')
if base and urlsplit(base).scheme!='https': raise ValueError('SITE_URL must use HTTPS')
insta_url='https://www.instagram.com/productwithsasi/'
li_url='https://linkedin.openinapp.co/f9dyq'
labels=['All Companies','Verified Hybrid','Currently Hiring']
sub={
 'COMPANY_ICON':company_icon, 'PIN_ICON':pin, 'CALENDAR_ICON':calendar, 'INFO_ICON':info, 'SEARCH_ICON':search,
 'HEADER_SOCIALS':a(insta_url,instagram,'social-link instagram','Follow productwithsasi on Instagram')+a(li_url,linkedin,'social-link','Follow productwithsasi on LinkedIn'),
 'FOOTER_SOCIALS':a(li_url,linkedin+' LinkedIn','follow','Follow Sasikumar on LinkedIn')+a(insta_url,instagram+' Instagram','follow secondary','Follow productwithsasi on Instagram'),
 'DATE_ISO':data['verifiedAt'], 'DATE_DISPLAY':date_display,
 'COMPANY_COUNT':str(len(companies)),'HYBRID_COUNT':str(sum(any(j['hybrid'] for j in c['jobs']) for c in companies)), 'HIRING_COUNT':str(sum(bool(c['jobs']) for c in companies)),
 'LOCATIONS':''.join(f'<option value="{e(loc)}">{e(loc)}</option>' for loc in dict.fromkeys(c['location'] for c in companies)),
 'CARDS':'\n'.join(cards), 'COVER_URL':e(base+'/cover.png' if base else 'cover.png'), 'OG_URL':f'<meta property="og:url" content="{e(base)}/">' if base else '',
}
html=(root/'template.html').read_text()
for key,value in sub.items(): html=html.replace('{{'+key+'}}',value)
assert '{{' not in html
(root/'index.html').write_text(html)
