from prices import note
from neighbourhood import pin,location
from plots import parcel
rows="""Super built-up|2,790–3,764 sq ft|Carpet area|1,873–2,520 sq ft|Homes|666|Outdoor sports|Tennis & pickleball|Tower elevation;Sunset view;Night view
Super built-up|3,067–9,859 sq ft|Carpet area|2,024–6,492 sq ft|Towers A and B|297 homes each|Duplexes|5 & 6 bedrooms|Residential towers;Podium from above;Office tower
Unit size|2,850–4,339 sq ft|Towers|6|Floors|46|Central landscape|7.5 acres|View from the courtyard;Club Grande;Dining and living area
Towers reported|2|Homes reported|1,018|Site|Plot 16|Surveys|239 & 240|Evening skyline;Pool deck;Living room
Homes|99|Height|G + 53|Towers|1|Clubhouse|4 levels|Tower at dusk;View from below;Arrival plaza
Homes|1,289|Towers|7|Height|G + 49 & G + 54|Clubhouse|1,20,000 sq ft|Tower group;Central courtyard;Lobby
Homes|1,398|Towers|8|Open space|80%|Basement levels|4|Clubhouse exterior;Garden terrace;Drawing room
Unit size|2,235–4,565 sq ft|Homes|711|Towers|2|Floors|57|Tower elevation;Roof gardens · sketch;Twin towers · sketch
Unit size|5,250–7,460 sq ft|Towers|5|Floors|55|Site|Plot 1|Tower façades;Aerial perspective;Living area
Brochure plans|1,988–4,060 sq ft|Homes|928|3 BHK plans|1,988–2,944 sq ft|4 BHK plans|3,500–4,060 sq ft|Garden elevation;Tower profile;Arrival court
Unit size|5,735–7,790 sq ft|Towers|5|Floors|50|Clubhouse|60,000 sq ft|Residential towers;Courtyard from above;Rooftop terrace
Project page sizes|3,140–5,350 sq ft|Towers|3|Clubhouse|60,000 sq ft|Sky amenities|25,000 sq ft|Tower group;Master plan;Construction update · April 2026
Unit size|2,222–5,999 sq ft|Towers|2|Floors|57|Living room height|22.3 ft|Night elevation;Arrival lobby;Living room
Reported size|3,088–4,976 sq ft|Homes|1,261|Towers|5|Floors|46|Aerial perspective;Tower exterior;Pool deck
Unit size|2,744–5,472 sq ft|Height|G + 37|Clubhouse|65,000 sq ft|Sports|Tennis & swimming|Aerial perspective;Arrival lobby;Swimming pool
Starting size|2,560 sq ft|Towers|5|Floors|63|Clubhouse|50,000 sq ft|Tower group;Construction update;Wing A plan""".splitlines()
sources={3:('Marketing partner gallery','https://thegodrejepoque.com/'),9:('Prestige project brochure','https://vevarealty.com/wp-content/uploads/atbdp_temp/2574_Prestige-Clairemont-Lifestyle-Brochure-LR.pdf'),13:('Third-party gallery','https://www.sattvalago.net/gallery')}
styles="""
.listingpic{display:block;flex:none;width:120px;height:84px}.listingpic img{width:100%;height:100%;object-fit:cover;border-radius:6px}article>div:first-of-type{flex:2}
.detail h1{font-size:clamp(37px,5vw,70px);line-height:1.06}.detail small{color:#886135}.detail .row{margin:26px 0 18px}.detail .row>div{flex:1}.detail .row button{white-space:nowrap}
.gallery{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:repeat(2,min(17vw,210px));gap:8px;overflow:hidden;border-radius:12px}.gallery button{position:relative;overflow:hidden;padding:0;border-radius:0;background:#e6e6d9}.gallery button:first-child{grid-row:span 2}.gallery img{width:100%;height:100%;object-fit:cover;transition:transform .3s}.gallery button:hover img{transform:scale(1.035)}.gallery span{position:absolute;bottom:8px;left:8px;background:#10332ed9;color:white;padding:3px 10px;border-radius:4px;font-size:12px}
.credit{font-size:13px;color:#4e6762;max-width:none}.detail h2{font-size:34px;margin:32px 0 16px}.facts{display:grid;grid-template-columns:repeat(3,1fr);background:#e8efe8;border-radius:10px;padding:8px 22px;gap:0 20px}.facts div{padding:18px 0}.facts div:nth-child(n+4){border-top:1px solid #bfcec6}.facts dt{font-size:14px;color:#43625b}.facts dd{font:25px Georgia;margin:7px 0 0}.detail p{max-width:850px}.related{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.related img{width:100%;height:155px;object-fit:cover;border-radius:6px;display:block;margin-bottom:10px}.related a{font:22px Georgia}dialog:has(.zoom){width:min(1100px,96vw);background:#0d302c;color:white;padding:14px}.zoom{display:block;width:100%;height:68vh;object-fit:contain;margin:8px auto}.controls{display:flex;align-items:center;justify-content:space-between;gap:10px}.controls a{text-decoration:underline;color:white}.controls button{float:none!important;font-size:20px}
@media(max-width:850px){.listingpic{width:88px;height:66px}article>div:first-of-type{flex:1 1 55%}.facts{grid-template-columns:1fr 1fr;padding:4px 12px;gap:0 12px}.facts dd{font-size:19px}.facts div:nth-child(3){border-top:1px solid #bfcec6}.gallery{grid-template-columns:1fr 1fr;grid-template-rows:56vw 28vw}.gallery button:first-child{grid-column:span 2;grid-row:auto}.gallery span{font-size:10px;left:3px;bottom:3px;padding:2px 5px}.related{grid-template-columns:1fr}.detail .row>div{flex:100%}.related img{height:190px}.controls{font-size:12px}.controls button{padding:10px}.detail .row{gap:0}.detail .row button{margin:10px 0}.zoom{height:57vh}}
"""
light="""let current=0;
function zoom(j){let items=document.querySelectorAll('.gallery img');current=(j+items.length)%items.length;let im=items[current];show('<img class="zoom" src="'+im.src+'" alt="'+im.alt+'"><div class="controls"><button aria-label="Previous image" onclick="zoom(current-1)">←</button><div>'+(current+1)+' / 3 · '+im.alt+' · <a href="'+im.src+'" target="_blank" rel="noopener">Full size ↗</a></div><button aria-label="Next image" onclick="zoom(current+1)">→</button></div>')}
box.addEventListener('keydown',e=>{if(panel.querySelector('.zoom')&&['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();zoom(current+(e.key==='ArrowRight'?1:-1))}})"""
rows.append('Status|Registered residential|Residences|200|4 BHK layouts|9,106–10,042 sq ft|Proposed completion|20 Feb 2031|Tower illustration;Developer announcement;Plot 11 site plan')
logos={'APR Group':'apr-group','Brigade Group': 'brigade-group', 'Sri Sreenivasa Infra': 'sri-sreenivasa-infra', 'Godrej Properties': 'godrej-properties', 'My Home Constructions': 'my-home-constructions', 'Yula Constructions': 'yula-constructions', 'MSN Realty': 'msn-realty', 'Prestige Group': 'prestige-group', 'Rajapushpa Properties': 'rajapushpa-properties', 'The Trilight': 'the-trilight', 'Sattva Group': 'sattva-group', 'GHR Infra': 'ghr-infra', 'Tripura Constructions': 'tripura-constructions', 'Aparna Constructions': 'aparna-constructions', 'Vision Infra Developers': 'vision-infra-developers'}

def page(i,p,projects,link,local=None):
 n,d,b,a,r,u,t=p
 brand=logos[d]
 tone=' navy' if brand in ('my-home-constructions','rajapushpa-properties','the-trilight','vision-infra-developers') else ''
 role='Project brand' if brand=='the-trilight' else 'Developer'

 row=(local[0] if local else rows[i]).split('|')
 caps=row.pop().split(';')
 credit,src=(d,u) if local else sources.get(i,(d,u))
 if not local and i==3:t+=' Tower and home counts come from secondary listings. Confirm both with Godrej before relying on them.'
 if not local and i==11:t='The Skyra page lists homes up to 5,350 sq ft, while the developer’s portfolio lists 5,235 sq ft. Ask for the approved floor plan and area schedule for the specific tower.'
 if not local and i==7:t='NEO includes Club Neo, a skydeck and a sky office. Ask how the office is booked and whether access is included in maintenance charges.'
 if not local and i==8:t='The developer lists five towers on Plot 1. Compare the bedroom dimensions, balcony depths and service entrances across the four-bedroom plans before choosing a floor.'
 if not local and i==13:t='<strong>Third-party information.</strong> Confirm these figures and the phase registration with Sattva. The illustrations come from an independent listing.'
 facts=['Configuration',b+' BHK','Land area',str(a)+' acres']+row
 facts=''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in zip(facts[::2],facts[1::2]))
 gallery=''.join(f'<button aria-label="Enlarge {c}" onclick="zoom({j})"><img src="{link(p)}{j}.webp" alt="{n} · {c}"><span>{c} ↗</span></button>' for j,c in enumerate(caps))
 others=sorted((x for x in projects if x!=p),key=lambda x:(x[1]!=d,not set(b.split(', ')).intersection(x[2].split(', ')),abs(float(str(a).strip('≈'))-float(str(x[3]).strip('≈')))))[:3]
 related=''.join(f'<a href="{link(o)}"><img loading="lazy" src="{link(o)}thumb.webp" alt="">{o[0]} ↗<br><span>{o[2]} BHK · {o[3]} acres</span></a>' for o in others)
 from plots import tag
 config=''.join(f'<tr><td>{x} BHK</td><td>On request</td><td><button onclick="prepare(\'{x}\')">Request quote →</button></td></tr>' for x in b.split(', '))
 opts=''.join(f'<option>{x} BHK</option>' for x in b.split(', '))
 highlights=''.join(f'<li>{k} · {v}</li>' for k,v in zip(row[::2],row[1::2]))
 return f"""
<div class="mast"><a href="/"><img class="hc-logo" src="/hc-2.webp" width="165" height="53" alt="Housing Compass"></a><a href="/hyderabad/{'tellapur' if local else 'neopolis'}/">All projects</a><a href="#about">Overview</a><a href="#prices">Prices</a><a href="#photos">Gallery</a><a href="#location">Location</a><a href="#faq">FAQ</a><button onclick="compare()">Compare</button></div>
<main class="harbor">
<div class="lead">
<div class="stage"><img src="{link(p)}0.webp" alt="{n} exterior illustration" fetchpriority="high">
<div class="plaque"><strong>◆ &nbsp; {'Tellapur' if local else tag(n)} &nbsp; ◆</strong><h1>{n}</h1><div class="place">{pin}{local[1] if local else 'Neopolis · Kokapet'}, Hyderabad</div>
<div class="spec"><div>Configuration<b>{b} BHK</b></div><div>Project area<b>{a} acres</b></div></div>
<ul>{highlights}</ul><div class="developer-mark{tone}"><img src="/developers/{brand}.webp" width="126" height="52" alt="{role} · {d}"></div>
<a class="cta" href="#prices">Explore configurations ↓</a></div></div>
<aside id="enquire"><div class="badge">◆</div><h2>Enquire now</h2><p>Prepare a personalised enquiry for {n}.</p>
<form id="compose" onsubmit="event.preventDefault();draft()"><label>Preferred home<select id="choice">{opts}</select></label>
<label>Interested in<select id="purpose"><option>Price sheet and floor plan</option><option>Site visit</option><option>Availability and possession</option></select></label>
<label>Preferred visit time (IST) · Optional<input type="datetime-local" id="slot"></label>
<button>Create enquiry →</button></form><p class="fine">Review and copy your message before sending it yourself.</p></aside></div>
<div class="stripe">TG RERA &nbsp; {r if local else 'P024000'+r} &nbsp; · &nbsp; {d}{' · Third-party listing' if not local and i==13 else ''}</div>
<div class="wrap" id="about"><small>01 &nbsp; / &nbsp; OVERVIEW</small><h2>Project snapshot</h2><p>{t}</p><dl class="facts">{facts}</dl></div>
<div class="dark" id="prices"><div class="wrap"><small>02 &nbsp; / &nbsp; PRICING</small><h2>Configurations &amp; prices</h2>{note(n)}<table><thead><tr><th>Home</th><th>Price</th><th>Enquiry</th></tr></thead><tbody>{config}</tbody></table><p class="fine">Ask for an itemised quote for your preferred floor and unit. Availability and prices require confirmation.</p></div></div>
<div class="wrap" id="photos"><small>03 &nbsp; / &nbsp; GALLERY</small><h2>Explore {n}</h2><div class="gallery">{gallery}</div><p class="fine">Images from {credit}{" and the building permit plan" if n=="APR Olympia" else ""} · Marketing illustrations unless labelled as a plan or construction update. Select an image to enlarge.</p></div>
<div id="location"><div class="wrap"><small>04 &nbsp; / &nbsp; LOCATION</small>{location(n,local[1] if local else None)}{"" if local else parcel(n,a)}</div></div>
<div class="wrap" id="faq"><small>05 &nbsp; / &nbsp; BUYER GUIDE</small><h2>Frequently asked questions</h2>
<details><summary>What should I request before visiting?</summary><p>Ask for current inventory, a dated cost sheet including floor charges and parking, the carpet area of your chosen unit and its handover schedule.</p></details>
<details><summary>How do I arrange a visit to {n}?</summary><p>Choose Site visit in the enquiry form, select a preferred time and copy your draft. Send it to the sales team and wait for confirmation before travelling.</p><button onclick="visit({i})">Plan a site visit</button></details>
<h2>Compare nearby projects</h2><div class="related">{related}</div></div></main>
<script>
function prepare(v){{visit({i},true,v+' BHK')}}
function draft(){{visit({i})}}
</script>"""
