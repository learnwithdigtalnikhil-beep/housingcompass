from prices import quotes
import json
from pathlib import Path
from plots import land
import pipeline,tellapur,details,bangalore,mumbai

def render(places,projects,link):
    rows=[]
    def add(name,url,kind,keywords='',facts=None):
        rows.append([name,url,kind,keywords,bangalore.offers(name) if url.startswith('/bangalore/projects/') else quotes.get(name,[]),facts])
    for city,areas in places.items():
        path='/'+city.lower()+'/'
        add(city,path,'City guide',{'Bangalore':'Bengaluru','Mumbai':'Bombay','Hyderabad':'Hyd'}.get(city,''))
        for area in areas:
            if city=='Bangalore':
                add(area,bangalore.area_url(area.removesuffix(' Road')),'Locality · Bangalore')
                continue
            add(area,path+(area.lower()+'/' if city=='Hyderabad' else '?q='+area if city=='Mumbai' else ''),'Locality · '+city)
    base=pipeline.base
    add('Neopolis',base,'Locality · Kokapet, Hyderabad','West Hyderabad')
    for name,path in [('Plot numbers','plot-numbers'),('Property prices','property-prices'),('Upcoming projects','upcoming-projects')]:
        add(name,base+path+'/','Guide · Neopolis','Hyderabad Kokapet')
    for d in sorted({p[1] for p in projects+tellapur.items}):
        add(d,'/developers/'+d.lower().replace(' ','-')+'/','Developer','builder Hyderabad')
    for t in ['Apartments','Duplexes','Commercial Spaces']:
        add(t,'/property-types/'+t.lower().replace(' ','-')+'/','Property type','Hyderabad '+('offices retail' if t.startswith('Commercial') else ''))
    for i,p in enumerate(projects+tellapur.items):
        n,d,b=p[:3]
        neo=n in land
        plot=land[n][0] if neo else ''
        area='Neopolis' if neo else 'Tellapur'
        label=area+(' · Plot '+plot if plot else '')+' · '+b+' BHK'
        tags=[d,'apartments flats West Hyderabad', 'Kokapet P024000'+p[4] if neo else p[5]+' P011000'+p[4]]
        facts=details.rows[i] if neo else p[7]
        for keyword in ('clubhouse','tennis','open space','sports','pool','swimming'):
            if keyword in facts.rsplit('|',1)[0].lower():
                tags.append('swimming pool' if keyword in ('pool','swimming') else keyword)
        if n=='My Home Nishada':tags.append('clubhouse')
        if n=='NEO by Yula':tags.append('lake views')
        if n=='The Cascades Neopolis':tags.append('helipads')
        if n=='Rise With 9 – The Trilight Residences':tags.append('sky deck observation deck')
        if n=='Brigade Gateway':tags.append('hotel')
        tags.extend('plot '+v for v in plot.split(' & ') if v)
        tags.extend(v+'bhk' for v in b.split(', '))
        if n in ('Brigade Gateway','Fortune Suraj Bhan Grande'):tags.append('duplexes')
        if n=='NEO by Yula':tags.append('Yula Globus')
        if n=='ONE by MSN':tags.append('1 by MSN')
        if n=='Prestige Clairemont':tags.append('Claremont')
        if n=='Brigade Gateway':tags.append('commercial offices Orion Mall World Trade Center')
        add(n,link(p) if neo else tellapur.link(p),label,' '.join(tags),{
            'developer':d,'area':str(p[3])+' acres',
            'rera':('P024000' if neo else 'P011000')+p[4],
            'plot':plot, 'location':('Neopolis, Kokapet' if neo else p[5])+', Hyderabad'
        })
    for n,d,num,status,*_ in pipeline.watch:
        add(n,link((n,)),status+' · Neopolis',d+' Hyderabad Kokapet upcoming')
    add('Grava Business Park',base+'#business','Commercial · Neopolis','My Home Group offices Hyderabad Kokapet')
    for area in bangalore.areas:
        if area not in ('Whitefield','Hebbal','Sarjapur'):add(area,bangalore.area_url(area),'Locality · Bangalore')
    bangalore.search_rows(add)
    mumbai.search_rows(add)
    return Path('finder.html').read_text().replace('/*MODEL*/',Path('search.js').read_text()).replace('SEARCH_INDEX',json.dumps(rows).replace('<',r'\u003c'))
