import json, re
from html import escape as esc
from pathlib import Path
import bangalore as bl
from urllib.parse import quote
records=json.loads(Path('mumbai.json').read_text())
def brand(d):return 'Lodha' if d=='Lodha Group' else d
def link(n):return '/mumbai/projects/'+bl.slug(n.replace('é','e'))+'/'
def conf(x):return x.replace(' & ',', ',max(0,x.count(' & ')-1))
rows=[(p['d'],p['n'],p['a'],'Mumbai','Apartment',conf(p['b']),p['status']) for p in records]
by_name={p['n']:p for p in records}
by_url={link(r[1]):r for r in rows}
def photo(n,large=False):
 return '/mumbai/images/'+link(n).split('/')[-2]+('-large' if large else '')+'.webp'
def logo(d,n):return bl.mark(brand(d),n)
def search_rows(add):
 for d in sorted(set(r[0] for r in rows)):
  add(d,'/mumbai/?developer='+quote(d,safe=''),'Developer · Mumbai','Mumbai builder Bombay')
 for d,n,l,z,k,b,s in rows:
  p=by_name[n]
  add(n,link(n),'Mumbai · '+l+' · '+b,' '.join([d,'Mumbai Bombay apartments flats',s,p['reg'],*re.findall(r'[0-9.]+',b),*[v+'bhk' for v in re.findall(r'[0-9.]+',b)]]),dict(developer=d,location=l+', Mumbai',city='Mumbai',rera=p['reg']))
def listing():
 def options(items):
  return ''.join('<option>'+esc(v)+'</option>' for v in sorted(set(items)))
 cards=''
 for i,(d,n,l,z,k,b,s) in enumerate(rows):
  target=by_name[n].get('date')
  summary='Target · '+target if target else 'Price on request'
  cards+=f'''<article data-dev="{esc(d)}" data-area="{esc(l)}" data-beds="{' '.join(re.findall('[0-9.]+',b))}">
  <a class="bl-photo" href="{link(n)}" aria-label="View {esc(n)}"><img loading="lazy" src="{photo(n)}" alt=""></a>
  <div><span>{esc(d)} · {esc(l)}</span><h3><a href="{link(n)}">{esc(n)} ↗</a></h3><span>{esc(summary)}</span></div>
  <div><span>Apartment</span><b>{b}</b></div><div><span>Status</span><b>{esc(s)}</b></div><button onclick="visit({i})">Plan visit</button></article>'''
 return f'''<main class="mb"><div class="mb-cover"><small>HOUSING COMPASS &nbsp; / &nbsp; CITY GUIDE</small><h1>Mumbai</h1><p>{len(rows)} residential projects across {len(set(r[0] for r in rows))} developers</p></div>
 <div id="projects"><h2>Find a home in Mumbai</h2>
 <div class="mb-controls"><input type="search" id="mq" placeholder="Project or neighbourhood" aria-label="Search Mumbai projects"><select id="md" aria-label="Developer"><option value="">All developers</option>{options(r[0] for r in rows)}</select><select id="ma" aria-label="Locality"><option value="">All localities</option>{options(r[2] for r in rows)}</select><select id="mbeds" aria-label="Bedrooms"><option value="">All layouts</option>{options(v+' BHK' for r in rows for v in re.findall('[0-9.]+',r[5]))}</select></div>
 <div class="mb-meta"><b role="status" id="mcount">{len(rows)} projects</b><button id="mreset">Clear filters</button></div>
 <div id="bl-list">{cards}</div>
 <p class="fine">Reviewed 31 December 2026. Images may be artist impressions. Dates are indicative completion targets. Confirm availability and the specific tower with the developer.</p></div></main>'''+Path('mumbai-filter.html').read_text()
def render(save):
 def page(url,title,body,group):
  save(url,esc(title),esc(title)+' · Compare Mumbai apartments, layouts and developers. Request a price or a site visit.',body,[(n,d,l,b,s) for d,n,l,z,k,b,s in group])
 page('/mumbai/','Mumbai residential projects',listing(),rows)
 for row in rows:
  d,n,a,z,k,b,s=row
  p=by_name[n]
  similar=sorted((r for r in rows if r!=row),key=lambda r:(a!=r[2],d!=r[0],r[5]!=b))[:3]
  detail=highlights[n]
  heading,facts,notes=snapshot(p,detail)
  body,group=bl.detail(row,(similar,logo,link,(facts,notes,"")))
  body=body.replace('Bangalore','Mumbai').replace('/bangalore/','/mumbai/').replace('Karnataka RERA','MahaRERA').replace('Mumbai, Karnataka','Mumbai, Maharashtra').replace('30 Dec 2026','31 Dec 2026').replace('Mumbai · Mumbai','Mumbai')
  body=body.replace('class="stage bl-stage">',f'class="stage bl-stage"><img src="{photo(n,True)}" alt="{esc(n)}"><span class="mb-caption">Project illustration</span>')
  body=body.replace('?dev=', '?developer=').replace('<dt>Zone</dt>','<dt>City</dt>').replace('MahaRERA number','MahaRERA registration number')
  body=body.replace('Reported RERA ID','Reported MahaRERA IDs' if ',' in p['reg'] else 'Reported MahaRERA ID').replace('Check the phase against MahaRERA.','Check your tower and phase on the MahaRERA portal.')
  if b=='On request':body=body.replace('<option>On request</option>','<option>All available layouts</option>').replace('<tr><td>On request<','<tr><td>All available layouts<')
  panel='<ul><li>Price on request</li>'
  if p.get('date'):panel+=f'<li>Target completion · {esc(p["date"])}</li>'
  panel+='</ul>'
  body=body.replace('Property type<b>Apartment</b>',f'Status<b>{esc(s)}</b>')
  body=body[:body.index('<ul>')]+panel+body[body.index('</ul>')+5:]
  body=body.replace('Project snapshot</h2>',f'Project snapshot</h2>{heading}')
  body=body.replace('04 &nbsp; / &nbsp; BUYER GUIDE','05 &nbsp; / &nbsp; BUYER GUIDE')
  body=body[:body.index('<div id="location">')]+gallery(n)+'<div id="location"><div class="wrap"><small>04 &nbsp; / &nbsp; LOCATION</small>'+vicinity(n,a)+body[body.index('<div class="paths">'):]
  for nearby in similar:
   target=link(nearby[1])
   body=body.replace(f'<a href="{target}">',f'<a href="{target}"><img loading="lazy" src="{photo(nearby[1])}" alt="">')
  page(link(n),n+' · '+a+', Mumbai',body,group)

highlights=json.loads(Path('mumbai-highlights.json').read_text())
galleries=json.loads(Path('mumbai-gallery.json').read_text())
places={key:poi for key,*poi in (line.split('|') for line in Path('mumbai-places.txt').read_text().splitlines())}
assert set(highlights)==set(galleries)==set(by_name)

def gallery(n):
 items=[('Project view',photo(n,True))]+[(label,link(n)+str(i)+'.webp') for i,(label,source) in enumerate(galleries[n],1)]
 assert len(items)==3 and all(Path('dist'+src).is_file() for _,src in items)
 buttons=''.join(f'<button aria-label="Enlarge {esc(label)}" onclick="zoom({j})"><img loading="lazy" src="{src}" alt="{esc(n)} · {esc(label)}"><span>{esc(label)} ↗</span></button>' for j,(label,src) in enumerate(items))
 return f'<div class="wrap" id="photos"><small>03 &nbsp; / &nbsp; GALLERY</small><h2>Explore {esc(n)}</h2><div class="gallery">{buttons}</div><p class="fine">Select an image to enlarge it. Marketing images and artist impressions may differ from the finished project.</p></div>'

def vicinity(n,a):
 from neighbourhood import pin
 group=highlights[n]['area']
 address=quote(n+', '+a+', Mumbai, Maharashtra',safe='')
 filters=['All','Nearby','Connectivity','Work hubs']
 buttons=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" onclick="filterPlaces(this)">{k}</button>' for i,k in enumerate(filters))
 entries=''
 for i,(place,kind) in enumerate(zip(places[group],[1,1,2,2,3]),1):
  dest=quote(place+', Mumbai, India',safe='')
  entries+=f'<a class="poi" data-group="{filters[kind]}" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&amp;origin={address}&amp;destination={dest}"><span>{pin}{i}</span><div>{esc(place)}</div><b>Route ↗</b></a>'
 return f'''<h2>Location &amp; nearby landmarks</h2><div class="vicinity">
 <div class="mapbox"><iframe loading="lazy" title="Map of {esc(n)}, Mumbai" src="https://maps.google.com/maps?q={address}&amp;z=14&amp;output=embed" referrerpolicy="no-referrer-when-downgrade"></iframe>
 <div class="mapbar"><b>Location map</b><a target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query={address}">Open in Maps ↗</a></div></div>
 <div class="nearby"><h3>{pin}<span>{esc(a)}, Mumbai</span></h3>
 <div class="filters" role="group" aria-label="Filter landmarks">{buttons}</div>{entries}
 <p class="fine">Select a destination for directions. Confirm the project entrance before travelling.</p></div></div>
 <script>function filterPlaces(btn){{const root=btn.closest('.vicinity');root.querySelectorAll('.filters button').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));root.querySelectorAll('[data-group]').forEach(p=>p.hidden=btn.textContent!=='All'&&p.dataset.group!==btn.textContent)}}</script>'''


specs=json.loads(Path('mumbai-specs.json').read_text())

def snapshot(p,detail):
 regs=p['reg'].split(', ')
 if specs[regs[-1]]['name']=='Birla Niyaara Phase-2' and 'Silas' in p['n']:regs.reverse()
 def grid(reg):
  values=[('MahaRERA number',reg)]
  values.extend((key,v) for key,v in specs[reg].items() if key not in ('source','registry','name'))
  return ''.join(f'<div><dt>{esc(key)}</dt><dd>{esc(v).replace(" / ", "<br>")}</dd></div>' for key,v in values)
 primary=specs[regs[0]]
 heading=icons(p,detail,primary,regs)
 heading+=f'<p>{esc(detail["description"].replace("The two high-rise wings","The high-rise wings"))}</p><h3 class="snapshot-heading">Registration details · {esc(primary["name"])}</h3>'
 notes=''.join(f'<details><summary>{esc(specs[r]["name"])}</summary><dl class="facts">{grid(r)}</dl></details>' for r in regs[1:])
 notes+='<p class="fine">Registration figures cover the named phase or building. Sample sizes are indicative. Confirm the selected plan, registration status and handover with the developer.</p>'
 return heading,grid(regs[0]),notes

sizes=json.loads(Path('mumbai-sizes.json').read_text())
paths=[
 'M12 22S4 14 4 9a8 8 0 1 1 16 0c0 5-8 13-8 13ZM15 9a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z',
 'M2 7 12 2l10 5v10l-10 5-10-5ZM2 7l10 5 10-5M12 12v10',
 'M1 22h22M3 22V7l9-5v20M12 7l9 4v11M7 9v1m0 3v1m0 3v1m9-5v1m0 3v1',
 'M2 7l10-5 10 5-10 5ZM2 12l10 5 10-5M2 17l10 5 10-5',
 'M1 11 12 2l11 9M4 9v13h16V9M9 22v-8h6v8',
 'M1 7h22v10H1ZM5 7v4m4-4v6m5-6v4m4-4v6',
 'M5 2h9l5 5v15H5ZM14 2v6h5M8 12h8M8 16h6',
 'M10 3q1 8 9 9-8 1-9 10-1-9-9-10 8-1 9-9ZM19 1v6m-3-3h6']
def icons(p,d,r,regs):
 n=p['n']
 metric=d['metric']
 area=('Registered land area',r.get('Registered area','On request'))
 if metric in ('Development area','Site area','Wider development'):area=(metric,d['value'])
 if n.endswith('One Hills'):area=('Site area','About 2 acres')
 buildings=('Registered buildings',r.get('Registered buildings',r.get('Buildings / wings','On request')))
 if metric in ('Residential wings','Residential towers') and n!='Prestige Nautilus':buildings=(metric,d['value'])
 if n=='Rustomjee Vista Bay':buildings=('Registered buildings','1')
 if n=='Rustomjee Ocean Vista':buildings=('Residential building','1')
 if n=='L&T Ahana':area=('Registered land area','766,823 sq ft')
 if n=='L&T Elixir Reserve':buildings=('Towers in development','8')
 if n=='Runwal Sanctuary':buildings=('Towers in development','5')
 floors=re.findall(r'\d+(?= / |$)',r.get('Floors',''))
 height='Up to '+max(floors,key=int) if len(set(floors))>1 else floors[0] if floors else 'On request'
 height={'Rustomjee Ocean Vista':'32','Oberoi Elysian':'67 · Tower C','L&T Elixir Reserve':'31','L&T Ahana':'Up to 77','Runwal Auris':'58','Shapoorji Pallonji BKC 9':'22'}.get(n,height)
 sample=sizes[n]['sample']
 size=('Sample carpet area','–'.join(format(float(x),',g') if '.' not in x else f'{float(x):,.2f}' for x in sample.split('–'))+' sq ft') if sample else ('Carpet area','On request')
 if 'carpet area' in metric.lower():size=(metric,d['value'])
 if n=='Godrej Horizon':size=('2 BHK plan sizes','777–836 sq ft')
 if n=='Silas at Birla Niyaara':size=('Indicative home sizes',size[1])
 usp={'Godrej Horizon':'3 BHK plans from 1,001 sq ft','Godrej Skyshore':'4 BHKs in both towers','Godrej Vistas':'Eastern Express Highway access','Godrej Nurture':'Rail access via Nahur','L&T Elixir Reserve':'Saki Vihar Road access','L&T Ahana':'350 m from Kurar Metro','L&T The Gateway':'Sky clubhouse','L&T Island Cove':'Mahim Junction access','Kalpataru Advay':'Near Don Bosco School','Rustomjee Ocean Vista':'Seafront decks','Rustomjee 180 Bayview':'Matunga Road rail access','Shapoorji Pallonji BKC 9':'BKC and highway access','Shapoorji Pallonji One Hills':'Multiple 3 BHK layouts','Silas at Birla Niyaara':'Four homes per floor','Runwal Malabar':'Just 10 homes','Runwal Sanctuary':'15,000 sq ft clubhouse','Raheja Modern Vivarea – South Tower':'Shared sports facilities'}.get(n,d['features'][0])
 cells=[('Location',p['a']),area,buildings,('Floors',height),('Unit variants','3 & 5 BHK' if n=='Runwal Malabar' else conf(p['b'])),size,('MahaRERA ID',regs[0]),('Project highlight',usp)]
 items=''.join(f'<div><dt><svg aria-hidden="true" viewBox="0 0 24 24"><path d="{path}"/></svg>{esc(label)}</dt><dd>{esc(value)}</dd></div>' for path,(label,value) in zip(paths,cells))
 scope=f'<p class="fine">Registration shown above · {esc(r["name"])}. Other phases are listed below.</p>' if len(regs)>1 else ''
 return f'<dl class="mb-overview">{items}</dl>'+scope
