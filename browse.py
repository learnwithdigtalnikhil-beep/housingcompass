import bangalore,mumbai
from pathlib import Path
from html import escape
import tellapur,pipeline
from collections import defaultdict

from neighbourhood import pin
from html import unescape

def listing(n,target,src,i,category,hyd,blr):
 name=unescape(n)
 note=''
 if name=='Grava Business Park':
  d,l='My Home Group','Neopolis'
  first=('Property type','Office space')
  second=('Market','Hyderabad')
 elif target in mumbai.by_url:
  d,_,l,z,k,b,status=mumbai.by_url[target]
  l+=', Mumbai'
  first=('Layouts',b)
  second=('Status',status)
  note=''
 elif target in blr:
  d,_,l,z,k,b,status=blr[target]
  ref=bangalore.research[name]
  rooms=bangalore.beds(b)
  if category=='Plots':
   if ref.get('size'):
    size='–'.join(f'{int(x.strip().replace(",","")):,}' for x in ref['size'].replace('–','-').split('-'))
    first=('Plot size',size+' sq ft')
   elif ref.get('count') and k=='Plotted':first=('Plots',str(ref['count']))
   else:first=('Property type','Plots')
  else:
   first=('Bedrooms',', '.join(rooms)) if rooms else ('Configuration',b)
  second=('Project area',str(ref['land'])+' acres') if ref.get('land') else ('Status',status)
  if name=='Prestige Codename O2':note='<span>Illustrative image</span>'
 else:
  d,l,b,a=hyd[target]
  first=('Bedrooms',b)
  second=('Project area',str(a)+' acres')
  if category=='Commercial Spaces':first=('Property type','Office & retail')
  if category=='Duplexes':
   first=('Bedrooms','5, 6') if name=='Brigade Gateway' else ('Configuration','Duplex')
 def metric(pair):
  return f'<div><span>{escape(pair[0])}</span><b>{escape(pair[1])}</b></div>'
 return f'<article><a class="listingpic" href="{target}"><img loading="lazy" src="{src}" alt="{escape(name)}"></a><div><span>{pin}{escape(d)} · {escape(l)}</span><h3><a href="{target}">{escape(name)} ↗</a></h3>{note}</div>{metric(first)}{metric(second)}<button onclick="visit({i})">Plan visit</button></article>'

def render(save,projects,link):
 hyd={link(p):(p[1],'Neopolis',p[2],p[3]) for p in projects}
 hyd.update({tellapur.link(p):(p[1],p[5],p[2],p[3]) for p in tellapur.items})
 blr={bangalore.link(r[1]):r for r in bangalore.rows}
 groups=defaultdict(list)
 apartments=[]
 duplexes=[]
 for p,url,area in ([(p,link(p),'Neopolis') for p in projects]+[(p,tellapur.link(p),'Tellapur area') for p in tellapur.items]):
  n,d,b=p[:3]
  item=(n,url,area+' · '+b+' BHK')
  groups[d].append(item)
  apartments.append(item)
  if n in ('Brigade Gateway','Fortune Suraj Bhan Grande'):
   duplexes.append((n,url,area+' · '+('5 & 6 BHK sky duplexes' if n=='Brigade Gateway' else 'Duplex options')))
 for n,d,num,status,*_ in pipeline.watch:
  groups['Yula Constructions' if num=='19' else d].append((n,link((n,)),status+' · Neopolis'))
 aliases={'Sattva (Salarpuria Sattva)':'Sattva Group','Lodha (Macrotech)':'Lodha','Manikchand x Svamitva':'Svamitva','Subh (Dealmakers)':'Subha Terra Tones'}
 for d,n,l,z,k,b,status in bangalore.rows:
  brand=aliases.get(d,d)
  if d=='Puravankara / Provident':
   brand='Provident Housing' if n.startswith('Provident') else 'Puravankara'
  if Path('dist/developers/'+bangalore.slug(brand)+'.webp').exists():
   groups[brand].append((escape(n),bangalore.link(n),escape(l)+' · Bangalore'))
 for d,n,l,z,k,b,status in mumbai.rows:
  item=(escape(n),mumbai.link(n),escape(l)+' · Mumbai')
  groups[mumbai.brand(d)].append(item)
  apartments.append(item)
 def section(key,title,options):
  links=''
  for name,items in options:
   slug=bangalore.slug(name) if key=='developers' else name.lower().replace(' ','-')
   url='/'+key+'/'+slug+'/'
   if key=='developers':
    tone=' dark-logo-bg' if slug in ('adarsh-developers','assetz','century-real-estate','embassy','house-of-hiranandani','lodha','maia','mahindra-lifespaces','nambiar-builders','poulomi-estates','subha-terra-tones','sumadhura','tata-housing','vaishnavi-group','my-home-constructions','rajapushpa-properties','the-trilight','vision-infra-developers') else ''
    label=f'<img class="builder-logo{tone}" src="/developers/{slug}.webp" alt="{name}" loading="lazy" width="154" height="80">'
    if not Path('dist/developers/'+slug+'.webp').exists():label=f'<b style="display:block;text-align:center;padding:10px;font:600 17px Outfit">{escape(name)}</b>'
    links+=f'<a href="{url}"><span>{label}</span></a>'
   else:
    links+=f'<a href="{url}"><img src="/types/{slug}.webp" alt="" loading="lazy"><div><b>{name} <span aria-hidden="true">→</span></b></div></a>'
   content=f'<main class="detail"><a href="/#{key}">← {title}</a><h1>{name}</h1>'
   if items:
    content+='<div class="related">' if key=="developers" else '<div class="type-list">'
    for i,(n,target,info) in enumerate(items):
     src=''
     if target in mumbai.by_url:src=mumbai.photo(unescape(n))
     elif key=='property-types' and target.startswith('/bangalore/'):
      if n=='Prestige Codename O2':
       src='/types/plots.webp'
       info+=' · Illustrative image'
      else:src='/types/projects/'+target.rstrip('/').split('/')[-1]+'.webp'
     elif n=='Grava Business Park':
      src='/types/projects/grava-business-park.webp'
     elif not target.startswith('/bangalore/') and n not in {entry[0] for entry in pipeline.watch}:
      variant=2 if name=='Commercial Spaces' or (name=='Duplexes' and n=='Fortune Suraj Bhan Grande') else 0
      src=f'{target}{variant}.webp'
     if key=='property-types':
      assert src and Path('dist'+src).is_file(),n
      content+=listing(n,target,src,i,name,hyd,blr)
      continue
     image=f'<img loading="lazy" src="{src}" alt="">' if src else ''
     if not image:image='<div style="height:20px"></div>'
     content+=f'<a href="{target}">{image}{n} ↗<br><span>{info}</span></a>'
    content+='</div>'
   save(url,name+' | Property guide','Browse '+name+' with Housing Compass. Explore locations and project details.',content+'</main>',catalog=[(unescape(v[0]),mumbai.by_url[v[1]][0]) if v[1] in mumbai.by_url else (unescape(v[0]),(blr.get(v[1]) or hyd.get(v[1]) or ['My Home Group'])[0]) for v in items] if key=='property-types' else None)
  if key=='developers':
   return f'''<div class="brand-heading"><h2 id="developers">{title}</h2><div><button id="prev-brand" aria-label="Previous developers" aria-controls="brand-row" disabled>←</button><button id="next-brand" aria-label="Next developers" aria-controls="brand-row">→</button></div></div>
<div class="paths browse" id="brand-row" role="region" aria-labelledby="developers" tabindex="0">{links}</div>
<script>
(()=>{{
 const row=document.getElementById('brand-row'),prev=document.getElementById('prev-brand'),next=document.getElementById('next-brand');
 function sync(){{prev.disabled=row.scrollLeft<=1;next.disabled=row.scrollLeft+row.clientWidth>=row.scrollWidth-1}}
 function step(dir){{row.scrollBy({{left:dir*(row.children[1].offsetLeft-row.children[0].offsetLeft)*2,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'}})}}
 prev.onclick=()=>step(-1);next.onclick=()=>step(1);
 row.addEventListener('scroll',sync,{{passive:true}});window.addEventListener('resize',sync);sync()
}})()
</script>'''
  return f'<h2 id="{key}">{title}</h2><div class="city-grid type-grid">{links}</div>'
 developers=section('developers','Browse by Developer',sorted(groups.items(),key=lambda entry:(-len(entry[1]),entry[0])))
 commercial=[('Grava Business Park','/hyderabad/neopolis/#business','Office space · My Home Group'),('Brigade Gateway','/hyderabad/neopolis/brigade-gateway/','Mixed use · Offices, Orion Mall and hotel')]
 villas=[]
 plots=[]
 for d,n,l,z,k,b,status in bangalore.rows:
  item=(escape(n),bangalore.link(n),escape(l)+' · Bangalore')
  categories=bangalore.types[k].split('|')
  if 'Villas' in categories or (k=='Township' and 'villas' in b.lower()):villas.append(item)
  if 'Plots' in categories or (k=='Township' and 'plots' in b.lower()):plots.append(item)
 types=section('property-types','Browse by Property Type',[('Apartments',apartments),('Villas',villas),('Plots',plots),('Duplexes',duplexes),('Commercial Spaces',commercial)])
 return developers+types
