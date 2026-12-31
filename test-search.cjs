const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync(process.argv[2]||'dist/index.html','utf8');
const index=JSON.parse(html.match(/const entries=(.*?);\n/)[1]);
const model=html.slice(html.indexOf('function makeSearch('),html.indexOf('const find=makeSearch'));
const search=vm.runInNewContext(model+';makeSearch(index)',{index});
const results=q=>Array.from(search(q,'2026-12-30').rows,r=>r.name);
const pair=['Tripura Green Alpha','Rajapushpa Sierra'];
for(const q of ['aparments under 1 cr in hyderabad','2bhk flats under 100 lakhs in hyd','show me flats below ₹1,00,00,000 in Hyderabad','apartments under 1 crore INR in hyderabad','2 bedroom homes in Tellapur below one crore'])assert.deepEqual(results(q),pair,q);
assert.deepEqual(results('below 93.2 lakh in Hyderabad'),pair.slice(0,1));
assert.deepEqual(results('up to 93.2 lac in Hyderabad'),pair);
assert.deepEqual(results('Plot 1'),['ONE by MSN']);
assert.equal(results('Plot 11').length,2);
for(const q of ['3bhk under 1cr','flats under 1cr in Mumbai','flats under 50 lakh','villas under 1 crore','rent under 1cr'])assert.deepEqual(results(q),[],q);
assert.equal(search('under 1 crore','2027-03-01').rows.length,0);
for(const row of search('between 1 and 2 crore','2026-12-30').rows)assert(row.price>=1e7&&row.price<=2e7);
for(const [name,url,type,tags,offers] of index){
 const page=fs.readFileSync('dist'+url.split(/[?#]/)[0]+'index.html','utf8');
 for(const p of offers)assert(page.includes(p.label),name);
}
console.log('Passed search checks for',index.length,'entries');
assert.deepEqual(results(''),[]);
assert.deepEqual(results('My Home projects in Tellapur'),['My Home Sayuk','My Home Tridasa']);
assert.equal(results('Tell me about 3 BHK apartments in Tellapur').length,8);
for(const [query,answer] of [['Who built Skyra?','Rajapushpa Properties'],['Where is My Home Sayuk?','Tellapur village, Hyderabad'],['Plot number of Skyra','Plot 7'],['How many acres is My Home Nishada?','Land area · 16.68 acres'],['RERA number of Brigade Gateway','RERA P02400009142']]){
 assert.equal(search(query,'2026-12-30').rows[0].type,answer);
}
assert.equal(results('cheapest 2 BHK in Tellapur')[0],pair[0]);
assert(!html.includes('field.placeholder='));
assert(html.includes('placeholder="What are you looking for?"'));
const bangalore=JSON.parse(fs.readFileSync('bangalore.json','utf8'));
assert.equal(results('Bengaluru projects').length,bangalore.length);
assert(results('apartments under 1 cr in Bangalore').includes('Embassy Verde'));
const research=JSON.parse(fs.readFileSync('research.json','utf8'));
const city=fs.readFileSync('dist/bangalore/index.html','utf8');
const indexed=index.filter(e=>e[5]?.city==='Bangalore');
assert.equal(indexed.length,bangalore.length);
for(const [dev,name,area,zone,kind,beds,status] of bangalore){
 const entry=indexed.find(r=>r[0]===name);
 assert(entry && entry[5].developer===dev);
 const id=entry[1].split('/').at(-2);
 const panel=city.split('<article id="'+id+'"')[1].split('</article>')[0];
 const page=fs.readFileSync('dist'+entry[1]+'index.html','utf8');
 assert(page.includes('class="plaque"'));
 for(const [,code] of page.matchAll(/<script>([\s\S]*?)<\/script>/g))new vm.Script(code);
 for(const text of [dev,name,research[name]?.location||area,research[name]?.status||status])assert(panel.includes(text.replaceAll('&','&amp;')));
}
assert(!city.includes('CAT-A')&&!city.includes('CAT-B')&&!city.includes('CAT-C'));
for(const [,script] of city.matchAll(/<script>([\s\S]*?)<\/script>/g))new vm.Script(script);
