from html import escape as esc
from pathlib import Path
import json,re
rows=json.loads(Path('bangalore.json').read_text())
research=json.loads(Path('research.json').read_text())
assert set(research)<=set(r[1] for r in rows)
for row in rows:
 info=research.get(row[1],{})
 for ix,key in enumerate(['location','zone','type','config','status'],2):
  if key in info:row[ix]=info[key]
def advertised(p):
 return p['price'] if p.get('price') else ''
def offers(name):
 p=research.get(name,{})
 if not p.get('price'):return []
 amount,unit=re.search(r'₹([\d.]+) (Cr|lakh)',p['price']).groups()
 return [dict(amount=round(float(amount)*(10000000 if unit=='Cr' else 100000)),bed=None,label=advertised(p),until='2027-02-13',date='2026-12-30')]
def extra(n,k,info=None):
 p=research.get(n,{}) if info is None else info
 facts=[]
 def put(label,value):facts.append(f'<div><dt>{label}</dt><dd>{esc(str(value))}</dd></div>')
 if 'phase' in p:put('Coverage',p['phase'])
 if 'land' in p:put('Reported area',str(p['land'])+' acres')
 if 'count' in p:put('Reported plots' if k=='Plotted' else 'Reported units',f"{int(str(p['count']).replace(',','')):,}")
 if 'size' in p:
  size='–'.join(f"{int(v.replace(',','')):,}" for v in re.split('[-–]',p['size']))
  put('Plot sizes' if k=='Plotted' else (p.get('basis','Reported')+' area range'),size+' sq ft')
 for key,label in [('towers','Towers'),('floors','Floors'),('date','Listed possession target'),('reg','Reported RERA ID')]:
  if key in p:put(label,p[key])
 if 'open' in p:put('Open space',p['open']+'%')
 notes='<p>'+esc(p['note'])+'</p>' if 'note' in p else ''
 if not p.get('sources'):notes+='<p>We could not confirm a matching project from public records. Ask for the promoter name, exact locality and registration details before relying on this listing.</p>'
 if p.get('sources'):notes+='<p class="fine">Figures come from developer materials or third-party listings and may cover only part of the project. Confirm the phase, whether sizes refer to carpet or saleable area, and the handover date with the developer.</p>'
 if 'reg' in p:notes+='<p class="fine">This registration number was published in project materials or a listing. Check the phase against Karnataka RERA.</p>'
 price='<div class="bl-price"><b>'+advertised(p)+'</b><p>Project-level indication only. The price may exclude charges and may cover resale homes. Request a dated quote for your layout.</p></div>' if p.get('price') else ''
 return ''.join(facts),notes,price

def slug(name):
 return re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
assert len(set(slug(r[1]) for r in rows))==len(rows)
types={'Commercial':'Commercial|Retail|Office','Apartment + villas':'Apartments|Villas','Apartment':'Apartments','Villa':'Villas','Plotted':'Plots','Township':'Townships','Apartment + row houses':'Apartments|Row houses','Row house':'Row houses','Villa / gated plots':'Villas|Plots','—':'Unspecified'}
def beds(conf):
 out=set()
 for group in re.findall(r'((?:\d(?:\.5)?[ +&/\-]*)+)BHK',conf):
  nums=re.findall(r'\d(?:\.5)?',group)
  if '-' in group and len(nums)==2 and all(x.isdigit() for x in nums):
   nums=list(map(str,range(int(nums[0]),int(nums[1])+1)))
  out.update(nums)
 return sorted(out)
def search_rows(add):
 for d,n,l,z,k,b,s in rows:
  tags=' '.join([d,z,'Bangalore Bengaluru BLR',types[k].replace('|',' '),s,' '.join(x+'bhk' for x in beds(b))])
  p=research.get(n,{})
  fields={}
  if p.get('land'):fields['area']=str(p['land'])+' acres'
  if p.get('reg'):fields['rera']=p['reg']+' (reported)'
  add(n,link(n),'Bangalore · '+l+(' · '+k if k!='—' else ''),tags,dict(developer=d,location=l+', Bangalore',city='Bangalore',**fields))
from urllib.parse import quote
from neighbourhood import pin
from details import logos
areas=['Whitefield','Sarjapur','Devanahalli','Bannerghatta','Yelahanka','Hennur','Thanisandra','Varthur','Hebbal','Banashankari','Hoskote','Kanakapura','Electronic City']
def link(name):return '/bangalore/projects/'+slug(name)+'/'
def area_url(area):return '/bangalore/'+slug(area)+'/'
def matches(r):return [a for a in areas if a.lower() in r[2].lower()]
def title(v):return esc(v) if v!='—' else 'On request'
def district(z):return (esc(z)+' Bangalore') if z!='—' else 'Bangalore'
def mark(d,n):
 brand={'Sattva (Salarpuria Sattva)':'sattva-group','Lodha (Macrotech)':'lodha','Manikchand x Svamitva':'svamitva','Subh (Dealmakers)':'subha-terra-tones','Whispering Greens (via Aspire)':'earthen-projects','Puravankara / Provident':'provident-housing' if n.startswith('Provident') else 'puravankara'}.get(d,slug(d))
 if d=='Griha Estates':return '<div class="bl-builder">Griha Estates · Identity unconfirmed</div>'
 file='legacy-mihira.svg' if d=='Legacy Global Projects' else brand+'.webp'
 assert Path('dist/developers',file).is_file(),file
 dark=brand in 'adarsh-developers assetz century-real-estate embassy house-of-hiranandani lodha maia mahindra-lifespaces nambiar-builders poulomi-estates subha-terra-tones sumadhura tata-housing vaishnavi-group legacy-global-projects'.split()
 tone=' navy' if dark else ''
 alt={'legacy-mihira.svg':'Legacy Mihira','earthen-projects.webp':'Earthen Projects'}.get(file,d)
 return f'<div class="developer-mark{tone}"><img src="/developers/{file}" width="126" height="52" alt="{esc(alt)}"></div>'

references={'arvind-itpl-road-project': 'arvind-skycrest', 'birla-evara': 'birla-trimaya-ph-1-3', 'brigade-banashankari-project': 'brigade-insignia', 'embassy-whitefield-project': 'embassy-greenshore', 'embassy-hebbal-project': 'embassy-verde', 'godrej-woodscapes': 'godrej-splendour', 'godrej-sarjapur-south-bangalore': 'godrej-vanantara', 'godrej-florenne': 'godrej-msr-city-incl-barca', 'l-t-thanisandra': 'l-t-raintree-boulevard', 'lodha-sadahalli': 'lodha-azur', 'mahindra-newhaven': 'mahindra-eden', 'garden-breeze-the-prestige-city': 'eaton-park-the-prestige-city', 'prestige-battersea': 'prestige-raintree-park', 'prestige-park-ridge': 'prestige-glenbrook', 'prestige-codename-o2': 'prestige-crystal-lawns', 'provident-meraki': 'provident-park-square', 'sattva-songbird': 'sattva-aaranya', 'sattva-ashraya': 'sattva-aqua-vista', 'shriram-yelahanka-row-houses': 'shriram-wyt-field', 'sarjapur-road-project': 'pursuit-of-a-radical-rhapsody', 'divyasree-quiet-side': 'divyasree-77-place'}
names={slug(r[1]):r[1] for r in rows}
names['divyasree-77-place']='DivyaSree 77 Place'
def backdrop(name):
 key=slug(name)
 if key=='misty-lake':return '<img src="/types/apartments.webp" alt=""><span class="reference-photo">Illustrative image</span>'
 chosen=references.get(key,key)
 caption=f'<span class="reference-photo">Developer portfolio · {esc(names[chosen])}</span>' if chosen!=key else ''
 src=f'/elevations/{chosen}.webp'
 assert Path('dist'+src).is_file(),src
 return f'<img src="{src}" alt="{esc(names[chosen])}" fetchpriority="high">{caption}'

def thumbnail(name,kind):
 src='/types/projects/'+slug(name)+'.webp'
 illustrative=not Path('dist'+src).is_file()
 if illustrative:
  category={'Plotted':'plots','Villa':'villas','Row house':'villas','Commercial':'commercial-spaces'}.get(kind,'apartments')
  src=f'/types/{category}.webp'
 illustrative=illustrative or slug(name) in {'embassy-hebbal-project','brigade-banashankari-project','arvind-itpl-road-project','embassy-whitefield-project','godrej-sarjapur-south-bangalore','sarjapur-road-project','l-t-thanisandra','prestige-park-ridge','garden-breeze-the-prestige-city'}
 caption='<small>Illustrative</small>' if illustrative else ''
 return f'<a class="bl-photo" href="{link(name)}" aria-label="{esc(name)}"><img loading="lazy" src="{src}" alt="">{caption}</a>'

def table(subset):
 cards=''
 for i,(d,n,l,z,k,b,s) in enumerate(subset):
  spec='|'.join(x+' BHK' for x in beds(b))
  ref=research.get(n,{})
  summary=advertised(ref) or (ref['size'].replace(' - ','–')+' sq ft' if ref.get('size') else '')
  line=f'<span>{esc(summary)}</span>' if summary else ''
  cards+=f'''<article id="{slug(n)}" data-dev="{esc(d)}" data-zone="{esc(z)}" data-kind="{types[k]}" data-beds="{spec}" data-status="{esc(s)}">
  {thumbnail(n,k)}<div><span>{esc(d)} · {esc(l)}</span><h3><a href="{link(n)}">{esc(n)} ↗</a></h3>{line}</div>
  <div><span>{title(k)}</span><b>{title(b)}</b></div><div><span>Status</span><b>{esc(s)}</b></div><button onclick="visit({i})">Plan visit</button></article>'''
 return Path('bangalore.html').read_text().replace('CARDS',cards).replace('TOTAL',str(len(subset)))
def detail(row,custom=None):
 d,n,l,z,k,b,s=row
 locality=None if custom else matches(row)
 parent=area_url(locality[0]) if locality else '/bangalore/'
 nearby=custom[0] if custom else sorted((r for r in rows if r!=row),key=lambda r:(r[2]!=l,not bool(set(matches(r))&set(locality)),r[3]!=z,r[4]!=k,r[0]!=d))[:3]
 badge,project_link=custom[1:3] if custom else (mark,link)
 related=''.join(f'<a href="{project_link(r[1])}">{esc(r[1])} ↗<br><span>{esc(r[2])} · {title(r[4])}</span></a>' for r in nearby)
 facts=''.join(f'<div><dt>{key}</dt><dd>{title(v)}</dd></div>' for key,v in [('Developer',d),('Property type',k),('Configuration',b),('Locality',l),('Zone',z),('Status',s)])
 additional,notes,price=custom[3] if custom else extra(n,k)
 facts=additional if custom else facts+additional
 choices=(['Studio'] if 'Studio' in b else [])+[x+' BHK' for x in beds(b)] or [b if b!='—' else 'Available layouts']
 opts=''.join(f'<option>{esc(x)}</option>' for x in choices)
 config=''.join(f'<tr><td>{esc(x)}</td><td>On request</td><td><button onclick="prepare({i})">Request quote →</button></td></tr>' for i,x in enumerate(choices))
 name=esc(n)
 check='usable office area and commercial terms' if k=='Commercial' else 'plot dimensions, approved layout and total land cost' if k=='Plotted' else 'carpet area, floor plan and itemised cost'
 return f'''<main class="harbor">
<div class="lead"><div class="stage bl-stage"><div class="plaque"><strong>◆ &nbsp; Bangalore &nbsp; ◆</strong><h1>{name}</h1>
<div class="place">{pin}{esc(l)} · {district(z) if not custom else "Mumbai"}</div>
<div class="spec"><div>Configuration<b>{title(b)}</b></div><div>Property type<b>{title(k)}</b></div></div>
<ul><li>Status · {esc(s)}</li>{'<li>Area · '+str(research[n]['land'])+' acres</li>' if research.get(n,{}).get('land') else ''}<li>Developer · {esc(d)}</li></ul>{badge(d,n)}
<a class="cta" href="#prices">Explore configurations ↓</a></div></div>
<aside id="enquire"><div class="badge">◆</div><h2>Enquire now</h2><p>Prepare a personalised enquiry for {name}.</p>
<form onsubmit="event.preventDefault();draft()"><label>Preferred layout<select id="choice">{opts}</select></label>
<label>Interested in<select id="purpose"><option>Price sheet and plans</option><option>Site visit</option><option>Availability and possession</option></select></label>
<label>Preferred visit time (IST) · Optional<input type="datetime-local" id="slot"></label><button>Create enquiry →</button></form><p class="fine">Review and copy your message before sending it yourself.</p></aside></div>
<div class="stripe">{esc(d)} · Bangalore · Updated 30 Dec 2026</div>
<div class="wrap" id="about"><small>01 &nbsp; / &nbsp; OVERVIEW</small><h2>Project snapshot</h2><dl class="facts">{facts}</dl>{notes}</div>
<div class="dark" id="prices"><div class="wrap"><small>02 &nbsp; / &nbsp; PRICING</small><h2>Configurations &amp; prices</h2>{price}<table><thead><tr><th>Layout</th><th>Price</th><th>Enquiry</th></tr></thead><tbody>{config}</tbody></table><p class="fine">Confirm the {check} with {esc(d)}.</p></div></div>
<div id="location"><div class="wrap"><small>03 &nbsp; / &nbsp; LOCATION</small><h2>{pin} {esc(l)}</h2><p>{district(z) if not custom else "Mumbai"}, Karnataka</p><div class="paths"><a href="{parent}">Browse {locality[0] if locality else 'Bangalore'} projects →</a><a href="/bangalore/?dev={quote(d,safe='')}#projects">Explore {esc(d)} →</a></div></div></div>
<div class="wrap" id="faq"><small>04 &nbsp; / &nbsp; BUYER GUIDE</small><h2>Frequently asked questions</h2>
<details><summary>What should I confirm with the developer?</summary><p>Ask for the Karnataka RERA number for this phase, the approved layout, current availability and a dated cost sheet. Directory status and published plans can change.</p></details>
<details><summary>How can I arrange a site visit?</summary><p>Choose a preferred date and copy the draft. Confirm your appointment with the sales team.</p><button onclick="visit(0)">Plan a site visit</button></details>
<h2>Compare other projects</h2><div class="related bl-related">{related}</div></div></main>
<script>
function prepare(i){{visit(0,true,document.getElementById('choice').options[i].value)}}
function draft(){{visit(0)}}
</script>''', [row]+nearby

def render(save,hero,paths,art):
 def page(path,label,body,subset):
  save(path,esc(label),esc(label)+' · Compare configurations, location and project status in Bangalore.',body,[(n,d,l,b,s) for d,n,l,z,k,b,s in subset])
 for a in ['']+areas:
  group=[r for r in rows if not a or a in matches(r)]
  assert group,a
  body=hero('BANGALORE · LOCALITY GUIDE' if a else 'CITY GUIDE',a or 'Bangalore','Compare properties by developer, configuration and project status.','#projects','Explore projects')+'<main>'
  body+=('<a href="/bangalore/">← Bangalore</a>' if a else '<h2 id="localities">Explore localities</h2>'+paths([(v,area_url(v)) for v in areas]))
  body+='<h2 id="projects">Projects</h2><p>December 2026 directory · Images may be artist impressions. Confirm status and availability with the developer.</p>'+table(group)
  page(area_url(a) if a else '/bangalore/',(a+', ' if a else '')+'Bangalore projects',body,group)
 for r in rows:
  body,group=detail(r)
  stage='class="stage bl-stage">'
  page(link(r[1]),r[1]+' · '+r[2]+', Bangalore',body.replace(stage,stage+backdrop(r[1])),group)

compare="""function compare(){const cards=document.querySelectorAll('#bl-list article');show('<h2>Compare projects</h2>'+(data.map(([n,d,l,b,s],i)=>cards[i]?.hidden?'':'<hr><h3>'+n+'</h3><p>'+d+' · '+l+'</p><p>'+b+' · '+s+'</p><button onclick="visit('+i+')">Plan visit</button>').join('')||'No matching projects'))}
"""
