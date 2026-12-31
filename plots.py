from pipeline import watch
land={'APR Olympia':('11','239 & 240'), 'MSN Plot 6':('6','Unverified'),'Yula Globus Plot 19':('19','239 & 240'),
'Brigade Barcelona':('20','239 & 240'),
'Brigade Gateway':('8','239 & 240'),
'Fortune Suraj Bhan Grande':('','52 & 55 (reported)'),
'Godrej Epoque':('16','239 & 240'),
'My Home 99':('','240 part'),
'My Home Grava':('','239 part'),
'My Home Nishada':('3 & 4','239 & 240'),
'NEO by Yula':('11','239 & 240'),
'ONE by MSN':('1','239 & 240'),
'Prestige Clairemont':('12','239 & 240'),
'Rajapushpa Casa Luxura':('2','239 part & 240 part'),
'Rajapushpa Skyra':('7','239 part & 240 part'),
'Rise With 9 – The Trilight Residences':('9','239 & 240'),
'Sattva Lago':('','239 & 240 (Phase I)'),
'Sattva LakeRidge':('','239 & 240'),
'The Cascades Neopolis':('14','239 & 240')}
def tag(n):
 if n=='APR Olympia':return 'Part of Plot 11'
 v=land[n][0]
 return ('Plots ' if '&' in v else 'Plot ')+v if v else 'Plot unconfirmed'
def parcel(n,a):
 v,s=land[n]
 note='The area covers both plots together.' if '&' in v else 'This is the published project area. Check the phase boundary on the approved layout.'
 if not v:note='A numbered Neopolis plot has not been confirmed. The survey reference identifies land in Kokapet, not a unique layout plot.'
 if n=='APR Olympia':note='APR Olympia occupies part of Plot 11. NEO by Yula has a separate registration on the same numbered plot.'
 if n=='Sattva Lago':note+=' The reported 10 acres describe the wider development. Phase I is listed separately at about 6 acres.'
 return f'<h2>Land details</h2><dl class="facts"><div><dt>Neopolis plot no.</dt><dd>{v or "Unconfirmed"}</dd></div><div><dt>Survey nos.</dt><dd>{s}</dd></div><div><dt>Project land</dt><dd>{a} acres</dd></div></dl><p>Kokapet · Gandipet · Ranga Reddy</p><p class="credit">{note}</p><p><a href="/hyderabad/neopolis/plot-numbers/">Compare plot numbers →</a></p>'
def directory(projects,link):
 out='<main class="detail"><a href="/hyderabad/neopolis/">← Neopolis</a><h1>Neopolis plot numbers</h1><p>Find projects by layout plot number in Kokapet. Several plots share the same survey numbers. Land area refers to the whole project and may differ from the registered area of a single phase.</p>'
 for n,d,b,a,r,u,t in sorted(projects+[(n,d,'','','','','') for n,d,*_ in watch],key=lambda p:int((land[p[0]][0] or "999").split()[0])):
  v,s=land[n]
  if not b:
   status=next(x[3] for x in watch if x[0]==n)
   out+=f'<article><div><span>{tag(n)} · {status}</span><h3><a href="{link((n,))}">{n} →</a></h3></div><div><span>{d}</span></div></article>'
   continue
  if n=='Fortune Suraj Bhan Grande':out+='<h2>Plot number unconfirmed</h2><p>These projects have survey references only. Confirm their boundaries on the approved layout.</p>'
  out+=f'<article><div><span>{tag(n)}</span><h3><a href="{link((n,))}">{n} →</a></h3></div><div><span>Survey nos.</span><b>{s}</b></div><div><span>Project land</span><b>{a} acres</b></div></article>'
 return out+'</main>'
