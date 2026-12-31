from neighbourhood import pin,location
from plots import land,tag,directory
from pathlib import Path
import json
projects=[
('Brigade Gateway','Brigade Group','3, 4, 5, 6',9.7,'09142','https://www.brigadegroup.com/residential/projects/hyderabad/brigade-gateway','The three- and four-bedroom homes are single residences. Five- and six-bedroom layouts are sky duplexes. Brigade lists 2,024–6,492 sq ft of carpet area across the range. Ask for the carpet area of the specific plan you choose.'),
('My Home 99','My Home Constructions','4',1.74,'05469','https://www.myhomeconstructions.com/my-home-99','A single tower with four-bedroom homes, private lobbies and sit-outs. On a visit, check the lift entrance and the sightlines from the sit-out of your preferred floor.'),
('My Home Nishada','My Home Constructions','3, 4',16.68,'04696','https://www.myhomeconstructions.com/my-home-nishada','Eight towers share landscaped courtyards and a clubhouse with over 1 lakh sq ft of amenities. Walk the route from your chosen tower to the clubhouse and main gate before deciding.')]
projects += [
('Brigade Barcelona','Brigade Group','3, 4',4.05,'11156','https://www.brigadegroup.com/residential/projects/hyderabad/brigade-barcelona','Barcelona is the smaller of the two Brigade sites listed here. Compare its three- and four-bedroom layouts with Gateway and ask which amenities are shared across towers.'),
('Fortune Suraj Bhan Grande','Sri Sreenivasa Infra','3.5, 4',12,'10031','https://infra.srisreenivasa.com/grande/','Six towers surround a central landscaped area. The developer lists duplex options alongside 3.5 and 4 BHK homes. Check the dimensions of the additional room before using it as a study.'),
('Godrej Epoque','Godrej Properties','3, 4','≈5','11291','https://www.godrejproperties.com/hyderabad/residential/godrej-epoque','Godrej identifies the site as Plot 16 in Kokapet. Ask for a floor plan and tower orientation for each available unit. The land area shown is rounded.'),
('My Home Grava','My Home Constructions','4',17.52,'07342','https://www.myhomeconstructions.com/my-home-grava','Grava Residences spans seven towers with 1,289 homes. The developer lists a 1.2 lakh sq ft clubhouse. Compare the walk to shared facilities with the single-tower layout at My Home 99.'),
('NEO by Yula','Yula Constructions','3, 4',4.36,'10006','https://www.yulaconstructions.com/resources','The developer’s resources page includes the NEO brochure. Use the project registration number to distinguish this scheme from other Yula developments when requesting floor plans.'),
('ONE by MSN','MSN Realty','4',7.7,'09393','https://www.msnrealty.com/project/onebymsn','A four-bedroom development in Neopolis. Compare the separation between living areas and bedroom corridors with the plans at Grava and Casa Luxura.'),
('Prestige Clairemont','Prestige Group','3, 4',7.56,'05677','https://www.prestigeconstructions.com/residential-projects/hyderabad/properties-in-west-hyderabad','Prestige lists 928 apartments across the development. Compare the number of homes served by each lift lobby and check parking access from your tower.'),
('Rajapushpa Casa Luxura','Rajapushpa Properties','4',7.75,'07302','https://rajapushpa.in/projects/residential/casa-luxura-apartments-kokapet-hyderabad','The four-bedroom plans span 5,735 to 7,790 sq ft according to Rajapushpa. Request the carpet-area breakdown for each plan before comparing prices.'),
('Rajapushpa Skyra','Rajapushpa Properties','3, 4',6.5,'09520','https://rajapushpa.in/projects/residential/skyra-apartments-kokapet-hyderabad','Three towers offer layouts from 3,140 to 5,235 sq ft. Skyra includes a three-bedroom option for buyers comparing Rajapushpa projects in Kokapet.'),
('Rise With 9 – The Trilight Residences','The Trilight','3, 4',3.6,'09942','https://risewith9neopolis.com/','Look for Plot 9 in Neopolis. The project features double-height living spaces. Confirm the exact layout and usable floor area of your preferred home.'),
('Sattva Lago','Sattva Group','3, 3.5, 4',10,'10916','https://www.sattvalago.net/master-plan','Third-party listing. The site area, configurations and registration number need developer confirmation. Request the registration certificate for the proposed phase before relying on any figures.'),
('Sattva LakeRidge','Sattva Group','3, 4, 5',9.5,'06230 / P02400006231','https://lakeridge.sattvagroup.com/','The project page lists two registration numbers and unit sizes from 2,744 to 5,472 sq ft. Confirm which registration applies to the tower you plan to visit.'),
('The Cascades Neopolis','GHR Infra','3, 4',7.34,'09538','https://ghrinfra.in/thecascades-neopolis/','GHR describes a smart-home community with a 50,000 sq ft clubhouse. Request a list of included automation features and check which require ongoing subscriptions.')]
projects.sort()
import pipeline
projects.append(('APR Olympia','APR Group','2, 4',3.17,'10614','https://aprinfra.com/project/olympia','APR Olympia occupies part of Plot 11 in Neopolis Layout II. Registration records list 199 four-bedroom residences and one two-bedroom unit. The reported 9,106–10,042 sq ft range applies to four-bedroom plans. Confirm the saleable and carpet areas on the unit schedule, and check whether the single two-bedroom unit is available.'))
comparison=[p[:5] for p in projects]+[[n,d,'','',None,status,linkurl] for n,d,num,status,*_ in pipeline.watch for linkurl in [pipeline.base+n.lower().replace(' ','-')+'/']]
def label(n):return ' · Registered residential' if n=='APR Olympia' else ' · Third-party details' if n=='Sattva Lago' else ''

def slug(p):return p[0].lower().replace(' – ',' ').replace(' ','-')
def link(p):return '/hyderabad/neopolis/'+slug(p)+'/'
css="""*{box-sizing:border-box}body{margin:0;color:#0A0E2B;background:#faf9f3;font:16px Arial}nav,main,footer{width:min(1160px,90%);margin:auto}nav,section,article,.row{display:flex;align-items:center;gap:22px}nav{height:80px}a{color:inherit;text-decoration:none}a:hover{text-decoration:underline}nav a:first-child{margin-right:auto;font:bold 24px Georgia;letter-spacing:-1px}button,select,input{font:inherit;padding:13px 18px;border-radius:6px;border:1px solid #bdd0c9;color:inherit;background:white;cursor:pointer}button{background:#0A0E2B;color:white;border:none}button:hover{background:#24665a}header{background:#0A0E2B;color:#fffbee;position:relative;overflow:hidden}section{width:min(1160px,90%);margin:auto;min-height:350px;position:relative}h1,h2,h3{font:normal 42px Georgia;margin:12px 0;letter-spacing:-1.4px}h1{overflow-wrap:anywhere;font-size:clamp(42px,6.7vw,104px);letter-spacing:-.05em}small{font:bold 11px Arial;letter-spacing:2px;color:#ebba77}p{line-height:1.6;max-width:660px}header p{font-size:18px;color:#deebe2;max-width:470px}header svg{position:absolute;right:0;bottom:0;height:100%}main{padding:36px 0}.row{justify-content:space-between;flex-wrap:wrap;margin-bottom:18px}article{border-top:1px solid #c9d2c9;padding:24px 0}article>div:first-child{flex:2}article>div{flex:1}h3{font-size:29px;margin:4px 0}span,footer{font-size:14px;color:#45597a;line-height:1.8}article b{display:block;font:22px Georgia}article button{background:transparent;color:#0A0E2B;border:1px solid}article button:hover,button.active{background:#0A0E2B;color:white}footer{border-top:1px solid #c9d2c9;padding:26px 0}dialog{overflow:auto;max-height:85vh;width:min(640px,94%);border:none;border-radius:12px;color:inherit;padding:26px}dialog::backdrop{background:#051126aa}dialog button:first-child{float:right}dialog input,dialog select,textarea{width:100%;margin:8px 0 14px}textarea{font:16px Arial;padding:10px;height:125px}main p a,dialog a,footer a{text-decoration:underline}details{padding:18px 0;border-top:1px solid #ccd4cc}summary{cursor:pointer;font-weight:bold}@media(max-width:850px){header svg{opacity:.32;right:-160px}nav{gap:12px;font-size:13px}nav a:first-child{font-size:20px}nav button,article button{padding:11px}article{flex-wrap:wrap;gap:12px}article>div:first-child{flex:100%}article b{font-size:17px}h2{font-size:32px}section{min-height:310px}header p{max-width:320px}input{max-width:55%}.row{gap:8px}nav .biz,nav a:nth-child(2){display:none}}"""
art='<svg aria-hidden="true" viewBox="0 0 600 360"><circle cx="315" cy="176" r="130" fill="#d2b36e"/>'
for x,y,w in [(45,266,74),(128,205,90),(450,150,105),(217,108,100),(332,38,128),(496,230,90)]:
 art+=f'<g transform="translate({x} {y})" fill="#0A0E2B" stroke="#e8cb90" stroke-width=".8"><path d="M0 390V24L{w*.6} 0 {w} 20V390"/>'
 for i in range(0,w,6):
  h=abs(i-w*.6)*40/w
  art+=f'<path d="M{i} {h}V390" stroke="#6c85a8"/>'
 for i in range(0,360-y,11):art+=f'<path fill="none" d="M0 {24+i}l{w*.6} -24 {w*.4} 20"/>'
 art+='</g>'
art+='</svg>'
nav='<div class="mast"><a href="/"><img class="hc-logo" src="/hc-2.webp" width="165" height="53" alt="Housing Compass"></a><a href="/hyderabad/neopolis/#projects">Projects</a><a class="biz" href="/hyderabad/neopolis/#business">Commercial</a><a href="/hyderabad/neopolis/#guide">Area guide</a><button onclick="compare()">Compare</button></div>'
cards=''.join(f'<article data-kind="Residential" data-plots="{land[n][0]}" data-bed="{b}"><a class="listingpic" href="{link(p)}"><img loading="lazy" src="{link(p)}thumb.webp" alt="{n}"></a><div><span>{pin}{d}{label(n)} · {tag(n)}</span><h3><a href="{link(p)}">{n} ↗</a></h3></div><div><span>Bedrooms</span><b>{b}</b></div><div><span>Project area</span><b>{a} acres</b></div><button onclick="visit({i})">Plan visit</button></article>' for i,p in enumerate(projects) for n,d,b,a,*_ in [p])
cards+=pipeline.cards(link)
home=f'''<header>{art}<section><div><small>KOKAPET &nbsp; / &nbsp; HYDERABAD</small><h1>Explore Neopolis</h1><p>Compare 17 residential projects and follow two more plots in Kokapet, one proposed and one acquired at auction.</p><a class="action" href="#projects">Browse projects ↓</a></div></section></header>
<main id="projects"><div class="row"><h2>Projects &amp; plots <span id="total">19</span></h2><div><input type="search" placeholder="Project, developer or plot" aria-label="Project, developer or plot" id="q" oninput="filterList()"> <select id="kind" aria-label="Listing type" onchange="filterList()"><option value="">All listings</option><option>Residential</option><option>Proposed</option><option>Land acquired</option></select> <select id="beds" aria-label="Bedrooms" onchange="filterList()"><option value="">All beds</option>{''.join(f'<option value="{j}">{j} BHK</option>' for j in [2,3,3.5,4,5,6])}</select></div></div>{cards}<p id="none" hidden>No matching projects. Clear the search or change the bedroom count.</p>
<div id="business" style="padding-top:30px"><h2>Commercial projects</h2><p>Grava Business Park · My Home Group</p><p>Office space in Neopolis, separate from Grava Residences.</p><p>Brigade Gateway · Brigade Group</p><p>The master plan includes World Trade Center offices, Orion Mall and an InterContinental hotel. These are components of one development. Check opening dates with Brigade.</p></div>
<div id="guide" style="padding-top:44px"><h2>Neopolis area guide</h2><details open><summary>Where is Neopolis?</summary><p>Neopolis is in Kokapet, west Hyderabad. Check the route to your workplace at your usual travel time. Ask each developer for the exact visitor entrance.</p></details>
<details><summary>How do I compare apartment prices?</summary><p>Request dated cost sheets for the same floor band. Add parking, amenities, floor premiums and applicable charges. Divide each total by the corresponding carpet area for a comparable cost per usable square foot.</p></details><details><summary>What should I check before a site visit?</summary><p>Confirm available units, orientation and possession estimates. Verify the registration number shown on the project page with Telangana RERA and compare the approved plan with the unit shown.</p></details><details><summary>How are projects selected?</summary><p>This independent guide covers named developments identified in the September 2026 project roundup and developer publications. It excludes unnamed land parcels and unconfirmed launches. Project area refers to land, not apartment size. Registration numbers are supplied for lookup and have not been independently audited.</p></details></div></main>'''
js=r"""const mast=document.querySelector('.mast');
if(mast){
const toggle=document.createElement('button');
toggle.className='menuToggle';toggle.textContent='Menu';toggle.setAttribute('aria-expanded','false');
mast.append(toggle);
function expand(open){mast.classList.toggle('expanded',open);toggle.setAttribute('aria-expanded',String(open));toggle.textContent=open?'Close':'Menu'}
toggle.onclick=()=>expand(!mast.classList.contains('expanded'));
mast.addEventListener('click',e=>{if(e.target!==toggle)expand(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape')expand(false)});
}
const data=DATA,box=document.querySelector('dialog'),panel=document.querySelector('#panel');
function filterList(){let count=0;document.querySelectorAll('article').forEach(el=>{el.hidden=!((/^plot\s*#?\s*0*([1-9][0-9]*)$/i.test(q.value.trim()) ? el.dataset.plots.split(' & ').includes(String(Number(q.value.match(/[0-9]+/)[0]))) : el.textContent.toLowerCase().includes(q.value.trim().toLowerCase()))&&(!document.getElementById("kind")?.value||el.dataset.kind===document.getElementById("kind").value)&&(!beds.value||el.dataset.bed.split(", ").includes(beds.value)));el.style.display=el.hidden?'none':'flex';if(!el.hidden)count++});none.hidden=count>0;total.textContent=count}
function show(s){panel.innerHTML=s;if(!box.open)box.showModal();box.scrollTop=0}
function compare(){show('<h2>Compare projects</h2>'+data.map(([n,d,b,a,r,status,url],i)=>document.querySelectorAll('article')[i]?.hidden?'':status?'<hr><h3>'+n+'</h3><p>'+status+' · Launch unconfirmed</p><a href="'+url+'">View details →</a>':'<hr><h3>'+n+(n==='Sattva Lago'?' (third-party)':'')+'</h3><p>'+b+' bedrooms · '+a+' acres · RERA P024000'+r+'</p><button onclick="visit('+i+')">Plan visit</button>').join(''))}
function visit(i){show('<h2>Plan a visit</h2><p>'+data[i][0]+'</p><label>Preferred date and time (IST)<input type=datetime-local id=when></label><label>Enquiry draft<textarea id=note></textarea></label><div id=leadMount></div>');(when.onchange=()=>note.value='Hello, I would like to visit '+data[i][0]+(when.value?' on '+when.value.replace('T',' at ')+' IST':'')+'. Please confirm a slot and share available floor plans, an itemised price sheet and the entrance location.')();}"""
from details import styles,light,page
css+=styles
js+=light
css+=""".paths{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0 32px}.paths a,.action{display:inline-block;padding:13px 19px;background:#e4ecf7;border-radius:6px;font-weight:bold}.action{background:#f5ca8c;color:#0A0E2B;margin:6px 0 22px}.paths a:hover{background:#d5e3d5}.entry{max-width:780px}.entry label{display:block;margin:15px 0;line-height:1.6}.entry input[type=number]{width:100%;max-width:100%;margin-top:6px}nav a:first-child{font-size:22px}header h1{font-size:clamp(40px,5vw,76px)}@media(max-width:560px){nav a[href$="#guide"]{display:none}nav a:first-child{font-size:19px}header p{font-size:16px}}"""
base='/hyderabad/neopolis/'
def paths(items):
 return '<div class="paths">'+''.join(f'<a href="{url}">{name} →</a>' for name,url in items)+'</div>'
tools=paths([("Plot numbers",base+"plot-numbers/"),('Property prices',base+'property-prices/'),('Upcoming projects',base+'upcoming-projects/')])
home=home.replace('<main id="projects">','<main id="projects"><a href="/hyderabad/">Hyderabad</a> / Neopolis'+tools)

def save(path,title,desc,html,catalog=None):
 top="" if "class=\"harbor\"" in html else nav
 if path.startswith(('/developers/','/property-types/')):
  top=nav.split('</a>')[0]+'</a><a href="/#developers">Developers</a><a href="/#property-types">Property types</a><a href="/hyderabad/">Hyderabad</a></div>'
 script=js
 if catalog:
  script=js.replace('RERA P024000','RERA ')
  if top and not path.startswith("/property-types/"):top=nav.replace('/hyderabad/neopolis/#projects','#projects').replace('/hyderabad/neopolis/#guide','#guide').replace('/hyderabad/neopolis/#business','/hyderabad/neopolis/').replace('Commercial','Neopolis')
 if path.startswith(('/bangalore/','/mumbai/')):
  links=[('Projects','/bangalore/#projects')]+([('Overview','#about'),('Prices','#prices'),('Location','#location'),('FAQ','#faq')] if '/projects/' in path else [('Localities','/bangalore/#localities'),('Search all','/#search')])
  top='<link rel="stylesheet" href="/bangalore.css">'+nav.split('</a>')[0]+'</a>'+''.join(f'<a href="{u}">{t}</a>' for t,u in links)+'<button onclick="compare()">Compare</button></div>'
  if path.startswith('/mumbai/'):
   top='<link rel="stylesheet" href="/mumbai.css?v=8">'+top.replace('/bangalore/','/mumbai/').replace('<a href="/mumbai/#localities">Localities</a>','')
   top=top.replace('<a href="#location">','<a href="#photos">Gallery</a><a href="#location">')
  script=js.split('function compare()')[0]+bangalore.compare+'function visit(i)'+js.split('function visit(i)')[1]
 f=Path('dist'+path+'index.html');f.parent.mkdir(exist_ok=True,parents=True)
 attribution='<a href="/cities/credits.txt">Image licences</a>' if path=='/' else ''
 if path=='/' or path.startswith('/mumbai/'):attribution='<a href="/mumbai/">Mumbai</a><a href="/bangalore/">Bangalore</a><a href="/cities/credits.txt">Image licences</a>'
 f.write_text(f'<!doctype html><html lang="en-IN"><meta charset="utf-8"><link rel="icon" href="/hc-icon.png" type="image/png"><link rel="apple-touch-icon" href="/hc-touch.png"><meta name="theme-color" content="#0a0e2b"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | HousingCompass</title><meta name="description" content="{desc}"><style>{css}</style><link rel="stylesheet" href="/harbor.css?v=17">{top}{html}<footer><div class="footlinks"><a href="/"><img class="hc-logo" src="/hc-1.webp" width="165" height="53" alt="Housing Compass"></a><a href="/hyderabad/">Hyderabad</a><a href="/hyderabad/tellapur/">Tellapur</a><a href="/hyderabad/neopolis/">Neopolis</a><a href="/hyderabad/neopolis/plot-numbers/">Plot numbers</a><a href="/hyderabad/neopolis/property-prices/">Property prices</a>{attribution}</div>Independent project guide · Confirm registration, prices and availability directly.</footer><dialog><button aria-label="Close" onclick="this.parentNode.close()">×</button><div id="panel"></div></dialog><script>'+script.replace('DATA',json.dumps([p[:5] for p in catalog] if catalog else comparison))+'</script></html>')
save('/hyderabad/neopolis/','Neopolis Kokapet Apartments | Compare Hyderabad Projects','Explore Neopolis real estate in Kokapet, Hyderabad. Compare 2 to 6 bedroom homes and plan site visits.',home)
for i,p in enumerate(projects):
 n,d,b,a,r,u,t=p
 save(link(p),n+' | Neopolis, Kokapet, Hyderabad',n+' in Neopolis, Kokapet. Explore '+b+' BHK homes, project images, specifications and RERA details.',page(i,p,projects,link))
def hero(tag,title,copy,url,cta):
 return f'<header>{art}<section><div><small>{tag}</small><h1>{title}</h1><p>{copy}</p><a class="action" href="{url}">{cta} →</a></div></section></header>'
places={
'Hyderabad':('Tellapur','Kokapet','Kollur'),
'Bangalore':('Whitefield','Sarjapur Road','Hebbal'),
'Pune':('Hinjawadi','Kharadi','Baner'),
'Mumbai':('Bandra','Powai','Worli')}
tips={
'Tellapur':'Compare the drive from the actual gate to your office during peak hours. Check whether the advertised approach road is already open.',
'Kokapet':'Ask for the plot number and survey details to distinguish a Neopolis address from a nearby Kokapet listing.',
'Kollur':'For a villa, record plot area and built-up area separately. For an apartment, compare carpet area and monthly charges.'}
import browse,finder,bangalore,mumbai
browse_sections=browse.render(save,projects,link)
cities=paths([(c,'/'+c.lower()+'/') for c in places])
landmarks={
 'Hyderabad':('Charminar','Charminar_at_Hyderabad_Telangana_India.jpg','Kavali Chandrakanth KCK','by-sa/4.0'),
 'Bangalore':('Vidhana Soudha','Lighting_of_Vidhana_Soudha.jpg','Yashaswi.jayakumar','by-sa/4.0'),
 'Pune':('Shaniwar Wada','Front_view_of_Shaniwar_Wada_illuminated.jpg','DesiBoy101','by/4.0'),
 'Mumbai':('Gateway of India','Mumbai_03-2016_30_Gateway_of_India.jpg','A.Savin, Wikipedia','FAL')}
city_grid='<div class="city-grid">'+''.join(f'<a href="/{c.lower()}/"><img src="/cities/{c.lower()}.webp" alt="" loading="lazy"><div><b>{c} <span aria-hidden="true">→</span></b></div></a>' for c in places)+'</div>'
credit_text='City photos · Wikimedia Commons · Resized and converted to WebP. Each photo retains its listed licence.\n\n'
for c,(place,file,author,lic) in landmarks.items():
 if lic=='FAL':
  credit_text+=f'{place} — {author} · Free Art License 1.3 · cropped and resized by Housing Compass under the same licence.\nhttps://commons.wikimedia.org/wiki/File:{file}\nhttps://artlibre.org/licence/lal/en/\n\n'
  continue
 credit_text+=f'{place} — {author} · CC {lic.upper().replace("/", " ")}\nhttps://commons.wikimedia.org/wiki/File:{file}\nhttps://creativecommons.org/licenses/{lic}/\n\n'
Path('dist/cities/credits.txt').write_text(credit_text)
home_styles="""
.city-grid.type-grid{grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}.city-grid.type-grid a b{font-size:clamp(16px,1.4vw,20px)}.city-grid.type-grid a div{padding:15px 12px}
@media(max-width:1040px){.city-grid.type-grid{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px;scrollbar-color:var(--gold) transparent}.type-grid a{flex:0 0 clamp(225px,74vw,340px);scroll-snap-align:start}}
.city-grid{margin-bottom:32px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.city-grid a{display:block;overflow:hidden;background:white;border:1px solid #dbe3ef;border-radius:14px;color:var(--blue)}
.city-grid a:hover{border-color:var(--gold);text-decoration:none}
.city-grid img{display:block;width:100%;aspect-ratio:1.45;object-fit:cover}
.city-grid a>div{padding:14px 16px;border-top:3px solid var(--gold)}
.city-grid b{display:flex;justify-content:space-between;font:700 clamp(17px,2vw,23px) Outfit,Arial}
.city-grid em{display:block;margin-top:3px;color:#45597a;font:400 14px Outfit,Arial}
@media(max-width:820px){.city-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.city-grid a>div{padding:10px}.city-grid em{font-size:13px}}

#brand-row a{align-items:center;gap:12px;min-width:0}
#brand-row span{width:100%;aspect-ratio:1.45;display:block;position:relative}
.builder-logo{position:absolute;inset:0;display:block;width:100%;height:100%;object-fit:contain;padding:clamp(10px,1.4vw,20px)}
.builder-logo.dark-logo-bg{background:var(--blue)}
#brand-row{display:flex;flex-wrap:nowrap;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:thin;scrollbar-color:var(--gold) transparent;gap:16px;padding:5px 0 14px;margin-top:10px}
#brand-row a{flex:0 0 calc((100% - 48px)/4);scroll-snap-align:start;justify-content:center;padding:0;overflow:hidden;border:1px solid #dbe3ef;border-bottom:3px solid var(--gold)}
#brand-row a:is(:hover,:focus-visible){border-color:var(--gold);outline-offset:-4px}
@media(max-width:820px){#brand-row{gap:10px}#brand-row a{flex-basis:calc((100% - 10px)/2)}}
.brand-heading,.brand-heading>div{display:flex;align-items:center;gap:8px;justify-content:space-between}
.brand-heading h2{margin:0}
.brand-heading button{width:40px;height:40px;border-radius:50%;font-size:21px;padding:0}
.brand-heading button:disabled{opacity:.35;cursor:default}
@media(max-width:480px){.brand-heading h2{font-size:23px}.brand-heading button{width:35px;height:35px}}

.paths.browse{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.paths.browse a{display:flex;flex-direction:column;justify-content:space-between;gap:8px}
.paths.browse small{font:500 14px Outfit,Arial;letter-spacing:0;text-transform:none;color:#45597a}
@media(max-width:760px){.paths.browse{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:350px){.paths.browse{grid-template-columns:1fr}}
"""
css+=home_styles
save('/','Indian city and neighbourhood property guides','Explore Hyderabad projects and plan your home search across Indian cities.',hero('HOUSINGCOMPASS · INDIA','Find your locality','Explore residential projects in Bangalore, Hyderabad and Mumbai. Search by neighbourhood, developer or property type.','#search','Search projects')+'<main>'+finder.render(places,projects,link)+'<h2>Browse by City</h2>'+city_grid+browse_sections+'<h2>Featured in Neopolis</h2><div class="related">'+''.join(f'<a href="{link(p)}"><img src="{link(p)}0.webp" alt="">{p[0]} →</a>' for p in [projects[1],projects[5],projects[10]])+'</div>'+tools+'</main>')
css=css.removesuffix(home_styles)
for city,areas in {**places,'Chennai':('Sholinganallur','Porur','Velachery')}.items():
 path='/'+city.lower()+'/'
 if city=='Mumbai':
  mumbai.render(save)
  continue
 if city=='Bangalore':
  bangalore.render(save,hero,paths,art)
  continue
 if city=='Hyderabad':
  body=hero('CITY GUIDE','Hyderabad','Compare eight Tellapur area projects and 17 Neopolis projects, plus two upcoming plots.',base,'Explore Neopolis')+'<main><h2>Explore localities</h2>'+paths([('Neopolis',base)]+[(x,path+x.lower()+'/') for x in areas])+'<h3>Neopolis buyer tools</h3>'+tools+'</main>'
 else:
  body=f'<main class="detail"><a href="/">← Cities</a><h1>{city}</h1><p>Plan a neighbourhood comparison. Project listings are available in Bangalore, Hyderabad and Mumbai.</p><h2>Visit checklist</h2><p>Use these neighbourhoods as starting points. Select a location to track what you’ve checked during this session.</p>'+''.join(f'<details><summary>{x}</summary><div class="entry">'+''.join(f'<label><input type="checkbox"> {q}</label>' for q in ['Time the commute from '+x+' during rush hour','Check the last stretch from public transport to the entrance','Request a written monthly maintenance estimate'])+'</div></details>' for x in areas)+cities+'</main>'
 save(path,city+' property guide','Plan a home search in '+city+' across '+', '.join(areas)+'.',body)
for x,t in tips.items():
 if x=="Tellapur":continue
 save('/hyderabad/'+x.lower()+'/',x+' property guide',t,'<main class="detail"><a href="/hyderabad/">← Hyderabad</a><h1>'+x+'</h1><p>'+t+'</p><h2>Compare nearby homes</h2><p>Our current project directory covers Tellapur and Neopolis in Kokapet. Use its published configurations as a starting point for your shortlist.</p>'+paths([('Explore Neopolis',base)])+'</main>')
def guide(sl,title,desc,content):
 save(base+sl+'/',title,desc,f'<main class="detail"><a href="{base}">← Neopolis</a><h1>{title}</h1><p>{desc}</p>'+content+tools+'</main>')
guide('property-prices','Neopolis property prices','Compare a written quote using carpet area. Current developer price sheets have not been verified.','''<form class="entry" oninput="result.value=cost.valueAsNumber>0&&area.valueAsNumber>0?'₹'+Math.round(cost.valueAsNumber/area.valueAsNumber).toLocaleString('en-IN')+' per sq ft of carpet area':'Enter both values'"><label>Total quoted cost (₹)<input type="number" name="cost" min="1" placeholder="Total including charges"></label><label>Carpet area (sq ft)<input type="number" name="area" min="1" placeholder="From the unit plan"></label><h3><output name="result">Enter both values</output></h3></form><p>Include parking, floor premiums, taxes and mandatory charges consistently across quotes. The calculator uses only the figures you enter.</p>''')
pipeline.render(save,link,guide)
for p in projects:
 url=link(p)
 save('/'+slug(p)+'/',p[0],'New project address',f'<meta http-equiv="refresh" content="0;url={url}"><main><a href="{url}">Open {p[0]} →</a></main>')

save(base+'plot-numbers/','Neopolis plot numbers and survey details','Compare Kokapet project land areas, survey numbers and Neopolis plot numbers.',directory(projects,link))

import tellapur
tellapur.render(save,page,hero)
import leads
