// Supervised nearest-neighbour model. Fit character TF-IDF on the local catalogue
// and labelled property vocabulary so typos don't require an exact keyword hit.
function makeSearch(entries){
 const norm=t=>t.toLowerCase().replace(/[’']/g,'').replace(/[^a-z0-9.]+/g,' ').replace(/\bplots?\s*0*(\d+)\b/g,'plot$1').replace(/(\d)\s*bhk\b/g,'$1bhk').replace(/\.(?!\d)/g,' ').trim();
 const words=t=>norm(t).split(/\s+/).filter(Boolean);
 const samples=new Map();
 const records=entries.map(([name,url,type,extra,prices,facts])=>{
  const tokens=words([name,type,extra].join(' '));
  for(const w of tokens)if(/^[a-z]{4,}$/.test(w)) samples.set(w,w);
  return {name,url,type,prices,facts,tokens,title:norm(name),project:!!facts?.city||type.endsWith('BHK')};
 });
 const labels={
  apartments:'apartment apartments flat flats condo condos residences residential homes house houses units unit home',
  duplexes:'duplex duplexes',commercial:'commercial offices office',hyderabad:'hyderabad hyd hyderbad',
  below:'under below beneath cheaper less cheaper',above:'above exceeding higher over more greater beyond',
  upto:'within maximum max budget affordable upto',minimum:'minimum atleast min',
  tellapur:'tellapur telapur',neopolis:'neopolis neopolis',bangalore:'bengaluru bangalore blr',villas:'villa villas',plots:'plotted plots',townships:'township townships',pool:'swimming pool pools',clubhouse:'clubhouse clubhouses',helipads:'helipads helipad'
 };
 for(const [key,list] of Object.entries(labels))for(const term of list.split(' '))samples.set(term,key);
 const grams=w=>{
  const s='^'+w+'$',out=new Set();
  for(let n=2;n<=3;n++)for(let i=0;i+n<=s.length;i++)out.add(s.slice(i,i+n));
  return [...out]
 };
 const counts=new Map();
 for(const term of samples.keys())for(const g of grams(term))counts.set(g,(counts.get(g)||0)+1);
 const vector=w=>{
  const v=new Map(grams(w).map(g=>[g,1+Math.log((1+samples.size)/(1+(counts.get(g)||0)))]));
  const length=Math.hypot(...v.values());
  for(const [k,x] of v)v.set(k,x/length);
  return v
 };
 const training=[...samples].map(([w,label])=>[vector(w),label]);
 function predict(w){
  if(samples.has(w))return samples.get(w);
  if(!/^[a-z]{5,25}$/.test(w))return w;
  const x=vector(w);let best=w,max=.55;
  for(const [v,label] of training){
   let score=0;for(const [k,a] of x)score+=a*(v.get(k)||0);
   if(score>max){best=label;max=score}
  }
  return best
 }
 const stop=new Set(('what whats how much does do it tell about which who could we there nearby by prefer prefers must should has having comes include includes offer offers offering option suitable family families our live living move into plan planning projects project built made build built developers developer builders builder priced spend spending pay paying willing limit cap please i am looking look want need for searching search find show me some give us suggest recommend get buy purchase buying get seeking want interested need purchase sale available with of a an the in at from please any is are there can you my around located that which options property properties listings listing cost costing priced price prices range than to between and up budgeted rupees rs inr indian india like would have only where search give list all results').split(' '));
 return function search(raw,day=new Date().toISOString().slice(0,10)){
  const text=raw.toLowerCase().trim();
  const broad=/\b(luxury|luxurious|premium)\b/.test(text);
  const question=[
   ['rera',/\b(?:rera|registration)(?:\s+(?:number|no|id|details))?\b/],
   ['area',/\b(?:land area|project area|how many acres|land size|site area|acreage)\b/],
   ['location',/\b(?:where is|address|location)\b/],
   ['plot',/\b(?:which plot|what plot|plot number|plot no)\b(?![ .#]*\d)/],
   ['developer',/\b(?:who built|who developed|who is the builder|who is the developer|builder of|developer of)\b/]
  ].find(([,pattern])=>pattern.test(text));
  const field=question?.[0];
  const developersOnly=/^(?:show (?:me )?(?:all )?)?(?:developers?|builders?)$/.test(text);
  const highest=/\b(?:most expensive|highest priced|highest price|priciest)\b/.test(text);
  const priceIntent=highest||/\b(?:cheapest|lowest|affordable|cheaper|budget friendly|how much|costs?|prices?|pricing|rates?)\b/.test(text);
  const projectIntent=/\b(?:projects?|developments?)\b/.test(text)&&!/\bupcoming\b/.test(text);
  let s=(field?text.replace(question[1],' '):text)
   .replace(/\b(?:how many|what is the|what are the|which is the|could you|do you have|tell me about|do you know|does it|can i|i need|looking to|a list of)\b/g,' ')
   .replace(/\b(?:ultra[ -])?(?:luxury|premium|luxurious)\b/g,' ')
   .replace(/\b(?:have|has|having|include|including|includes|offers|offering|features|feature|comes with)\b/g,' ')
   .replace(/\bwhat['’]s\b/g,'what').replace(/\b(?:i['’]m|i['’]d|we['’]re|we['’]d)\b/g,' ')
   .replace(/\b(?:most expensive|highest priced|highest price|priciest|cheapest|least expensive|lowest priced|lowest|budget friendly|affordable|pricing|rates?|costs|starting price|starting from)\b/g,' ')
   .replace(/\b(?:club house|club-house)\b/g,'clubhouse').replace(/\blake[ -]facing\b/g,'lake views')
   .replace(/\b(?:in and around|close to|near|around)\b/g,' ')
   .replace(/\b(?:myhome)\b/g,'my home').replace(/\bplot\s*(?:no\.?|number|#)\s*(\d+)/g,'plot$1')
   .replace(/\b(?:budget of|budget is|budget|upto)\s*(?=under|below|above|over|between|up to)/g,' ')
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:bucks|rupees|inr)\b/g,'$1 ')
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:crores?|crs?|lakhs?|lacs?)\s*(?:or less|or below|and below)\b/g,m=>'upto '+m.replace(/(?:or less|or below|and below)$/,''))
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:crores?|crs?|lakhs?|lacs?)\s*(?:or more|or above|and above)\b/g,m=>'minimum '+m.replace(/(?:or more|or above|and above)$/,''))
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:b[ .-]*h[ .-]*k|bedrooms?)\s*(?:or|and)\s*(\d+(?:\.\d+)?)\s*(?:bhk|bedrooms?)\b/g,'$1bhk $2bhk')
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:crores?|crs?)\s*and\s*(\d+)\s*(?:lakhs?|lacs?)\b/g,(m,cr,l)=>+cr>+l/100?String(Math.round(+cr*1e7+ +l*1e5)):m)
.replace(/\b(\d+(?:\.\d+)?)\s*(crores?|crs?)\s*(\d+(?:\.\d+)?)\s*(lakhs?|lacs?|l)\b/g,(_,cr,u,l)=>String(Math.round(+cr*1e7+ +l*1e5)))
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:or|and|\/)\s*(\d+(?:\.\d+)?)\s*bhk\b/g,'$1bhk $2bhk')
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:crores?|crs?)\s*\+/g,'minimum $1 crore ')
   .replace(/\b(?:not more than|no higher than|at or below|up to a budget of)\b/g,'upto ').replace(/(\d),(?=\d)/g,'$1').replace(/₹|\brs\.?|\binr\b/g,' ')
   .replace(/\b(no more than|not above|at most|up to|less than or equal to|not exceeding)\b|<=/g,' upto ')
   .replace(/\b(at least|no less than|not below)\b|>=/g,' minimum ').replace(/</g,' below ').replace(/>/g,' above ')
   .replace(/\b(one|two|three|four|five|six|seven|eight|nine|ten)\b(?=[ -]*(?:bhk|bed|cr|lak|lac|crore))/g,w=>String('zero one two three four five six seven eight nine ten'.split(' ').indexOf(w)))
   .replace(/(\d(?:\.5)?)[ -]*(?:b\s*h\s*k|bed(?:room)?s?)\b/g,' $1bhk ')
   .replace(/\b(\d+(?:\.\d+)?)\s*(?:-|to|and)\s*(\d+(?:\.\d+)?)\s*(crs?|crores?|lacs?|lakhs?|l)\b/g,'$1 $3 to $2 $3');
  const amounts=[];
  s=s.replace(/\b(\d+(?:\.\d+)?)\s*(crores?|crs?|lakhs?|lacs?|l|million)\b|\b(\d{5,10})\b/g,(all,num,unit,rupees)=>{
   amounts.push(Math.round(rupees?+rupees:+num*(unit[0]==='c'?1e7:unit==='million'?1e6:1e5)));
   return ' '
  });
  s=s.replace(/\b(?:less than|lower than)\b/g,'below ').replace(/\b(?:higher than|more than)\b/g,'above ');
  const alternatives=[];
  s=s.replace(/\b(tellapur|neopolis|kokapet|hyderabad|bangalore|pune|mumbai)\s+(?:or|and|\/)\s+(tellapur|neopolis|kokapet|hyderabad|bangalore|pune|mumbai)\b/g,(_,a,b)=>{alternatives.push(a,b);return ' '});
  s=s.replace(/\b(?:developments?|communities|community|please|either|would like|help me|that are|built by)\b/g,' ');
  const terms=words(s).filter(w=>!stop.has(w)).map(w=>w==='home'&&/my[ -]home/.test(s)?'home':predict(w));
  const ops=['below','above','upto','minimum'],op=terms.find(t=>ops.includes(t))||'upto';
  const beds=terms.filter(w=>/^\d+(\.5)?bhk$/.test(w));
  const keys=terms.filter(w=>!ops.includes(w)&&!beds.includes(w));
  if(keys.includes('spaces')&&keys.includes('commercial'))keys.splice(keys.indexOf('spaces'),1);
  if(keys.includes('duplexes')||keys.includes('commercial')){const j=keys.indexOf('apartments');if(j>=0)keys.splice(j,1)}
  const invalid=amounts.length>2||(!amounts.length&&terms.some(w=>ops.includes(w)))||amounts.some(v=>v<=0);
  if(invalid)return {rows:[],message:'Please include a budget in rupees, lakhs or crores.'};
  const budget=amounts.length>0,low=Math.min(...amounts),high=Math.max(...amounts);
  const fits=v=>amounts.length===2?v>=low&&v<=high:op==='below'?v<high:op==='above'?v>high:op==='minimum'?v>=low:v<=high;
  const priceSearch=budget||priceIntent;
  const rows=[];
  for(const r of records){
   if(developersOnly&&r.type!=='Developer')continue;
   if((field||priceSearch||beds.length||projectIntent)&&!r.project)continue;
   if(field&&!r.facts?.[field])continue;
   if(alternatives.length&&!alternatives.some(k=>r.tokens.includes(k)))continue;
   if(!keys.every(k=>r.tokens.some(w=>/^(plot\d|\d)/.test(k)?w===k:w.startsWith(k))))continue;
   if(beds.length&&!beds.some(b=>r.tokens.includes(b)))continue;
   if(!keys.length&&!beds.length&&!priceSearch&&!alternatives.length&&!projectIntent&&!developersOnly&&!field)continue;
   let type=r.type,price=0;
   if(field)type=({plot:'Plot ',rera:'RERA ',developer:'',area:'Land area · ',location:''})[field]+r.facts[field];
   if(priceSearch){
    if(keys.includes('duplexes')||keys.includes('commercial'))continue;
    const offers=r.prices.filter(p=>p.until>=day&&(!budget||fits(p.amount))&&(!beds.length||beds.includes(p.bed+'bhk'))).sort((a,b)=>highest?b.amount-a.amount:a.amount-b.amount);
    if(!offers.length)continue;
    price=offers[0].amount;
    type=r.type.split(' · ')[0]+' · '+offers[0].label;
    const other=r.prices.find(p=>p.until>=day&&p.label.includes('Developer from')&&p.amount>price);
    if(other)type+=' · '+other.label;
   }
   const query=norm(raw);
   rows.push({name:r.name,url:r.url,type,price,score:r.title===query?0:r.title.startsWith(query)?1:r.project?2:3})
  }
  rows.sort((a,b)=>(highest?b.price-a.price:a.price-b.price)||a.score-b.score);
  const caveat=broad?'Luxury classification is unavailable. Showing matches for your other criteria. ':'';
  return {rows,budget:priceSearch||broad,message:caveat+(priceSearch?(rows.length?'Published prices reviewed 30 Dec 2026. Confirm availability, fees and total price with the seller.':'No published price matches these filters. Homes without a matching price are excluded.'):rows.length?'':'No matches. Try a locality, developer or plot number.') }
 }
}
