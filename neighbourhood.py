from math import radians,sin,cos,asin,sqrt

pin='<svg class="locpin" aria-hidden="true" viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 10c0 5.5-8 12-8 12S4 15.5 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.8"/></svg>'
# Area centres, not building entrances. West Hyderabad image is cropped from z13.
areas={'Neopolis':(17.400,78.314),'Tellapur':(17.468,78.285),'Osman Nagar':(17.445,78.287)}
points=[
 ('Nearby','Continental Hospitals',17.41766,78.33913),
 ('Nearby','Gachibowli Stadium',17.44678,78.34470),
 ('Nearby','University of Hyderabad',17.46,78.335),
 ('Connectivity','Raidurg Metro Station',17.4422,78.3773),
 ('Connectivity','Lingampally Railway Station',17.48375,78.3205),
 ('Work hubs','Amazon Hyderabad Campus',17.42129,78.34391),
 ('Work hubs','DLF Cyber City',17.44734,78.35649)]
def pos(lat,lon):
 from math import asinh,tan,pi
 x=((lon+180)/360*8192-5876)*256-170
 y=((1-asinh(tan(radians(lat)))/pi)*4096-3691)*256-80
 return f'left:{x/9:.2f}%;top:{y/9:.2f}%'
def location(n,local=None):
 from plots import tag
 area=('Osman Nagar' if 'Osman Nagar' in local and 'approach' not in local else 'Tellapur') if local else 'Neopolis'
 address=local or (tag(n)+' · ' if tag(n)!='Plot unconfirmed' else '')+'Neopolis, Kokapet'
 lat,lon=areas[area]
 def distance(p):
  a,b=p[2:]
  return 12742*asin(sqrt(sin(radians(a-lat)/2)**2+cos(radians(lat))*cos(radians(a))*sin(radians(b-lon)/2)**2))
 marks=rows=''
 for i,p in enumerate(sorted(points,key=distance),1):
  kind,name,a,b=p
  marks+=f'<span class="spot" data-group="{kind}" style="{pos(a,b)}">{i}</span>'
  rows+=f'<div class="poi" data-group="{kind}"><span>{pin}{i}</span><div>{name}</div><b>~{distance(p):.1f} km</b></div>'
 tabs=''.join(f'<button type="button" aria-pressed="{str(i==0).lower()}" onclick="filterPlaces(this)">{name}</button>' for i,name in enumerate(['All','Nearby','Connectivity','Work hubs']))
 return f'''<h2>Location &amp; nearby landmarks</h2><div class="vicinity">
 <div class="mapbox"><div class="aerial" role="img" aria-label="Satellite view of west Hyderabad. Numbers match the landmarks in the list.">
 <span class="area-marker" style="{pos(lat,lon)}">{pin}<b>{area}</b></span>{marks}
 <span class="imagery">Esri · Earthstar Geographics</span></div>
 <div class="mapbar"><b>Location map</b><span>Area overview · Not to scale</span></div></div>
 <div class="nearby"><h3>{pin}<span>{address}, Hyderabad</span></h3>
 <div class="filters" role="group" aria-label="Filter landmarks">{tabs}</div>{rows}
 <p class="fine">Approximate straight-line distances from the {area} area marker. Project entrances may be farther or closer.</p></div></div>
 <script>function filterPlaces(btn){{const root=btn.closest('.vicinity');root.querySelectorAll('.filters button').forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));root.querySelectorAll('[data-group]').forEach(p=>p.hidden=btn.textContent!=='All'&&p.dataset.group!==btn.textContent)}}</script>'''
