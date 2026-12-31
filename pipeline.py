from neighbourhood import pin,location
watch=[
 ('MSN Plot 6','MSN Realty','6','Proposed','msn-realty','Reports associate MSN Realty with Plot 6. The developer has yet to confirm the project name, plans or launch date in the materials we reviewed.','ONE by MSN occupies Plot 1. Its registration, sizes and prices apply only to that development.','one-by-msn','ONE by MSN'),
 ('Yula Globus Plot 19','Yula Constructions LLP & Globus Infracon LLP','19','Land acquired','yula-constructions','Yula Constructions LLP and Globus Infracon LLP secured this four-acre parcel at the HMDA auction for ₹524 crore, or ₹131 crore per acre.','The auction amount is a land price. Apartment configurations and prices remain unconfirmed. NEO by Yula occupies a separate site on Plot 11.','neo-by-yula','NEO by Yula')]
base='/hyderabad/neopolis/'
def cards(link):
 out=''
 for n,d,num,status,*_ in watch:
  url=link((n,))
  out+=f'<article data-plots="{num}" data-bed="" data-kind="{status}"><a class="listingpic plot-tile" href="{url}">Plot {num}</a><div><span>{pin}{d}</span><h3><a href="{url}">{n} ↗</a></h3></div><div><span>Status</span><b>{status}</b></div><a href="{url}">View details →</a></article>'
 return out
def render(save,link,guide):
 summaries=''
 for n,d,num,status,logo,desc,note,other,title in watch:
  url=link((n,))
  summaries+=f'<h2>{n}</h2><b>{status}</b><p>{desc}</p><a href="{url}">View Plot {num} →</a>'
  body=f'''<div class="mast"><a href="/"><img class="hc-logo" src="/hc-2.webp" width="165" height="53" alt="Housing Compass"></a><a href="{base}">All projects</a><a href="{base}upcoming-projects/">Upcoming projects</a></div>
<main class="harbor"><div class="stage land-stage"><img src="{base}{other}/0.webp" alt="{title}" fetchpriority="high"><span class="reference-photo">Developer portfolio · {title}</span><div class="plaque"><strong>◆ Plot {num} ◆</strong><h1>{n}</h1><div class="place">{pin}Neopolis · Kokapet, Hyderabad</div><ul><li>{status}</li><li>Launch date unconfirmed</li><li>Registration unverified</li></ul><div class="developer-mark"><img src="/developers/{logo}.webp" width="126" height="52" alt="{d.split(' & ')[0]}"></div><a class="cta" href="#status">Explore plot details ↓</a></div></div>
<div class="wrap" id="status"><small>{status} · Plot {num}</small><h2>{d}</h2><p>{desc}</p><p>{note}</p><p>“{n}” identifies the plot in this guide. The official development name is unconfirmed.</p><a href="{base}{other}/">Explore {title} →</a></div><div id="location"><div class="wrap"><small>LOCATION</small>{location(n)}</div></div></main>'''
  save(url,n+' | '+status+' in Neopolis',desc,body)
 guide('upcoming-projects','Upcoming projects in Neopolis','Track two plots awaiting launch details. Neither listing offers homes for booking.',summaries+'<h2>Registered residential project</h2><a href="'+base+'apr-olympia/">APR Olympia · Part of Plot 11 →</a>')
