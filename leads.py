import pathlib,json,re,html
root=pathlib.Path('dist')
pages=list(root.rglob('*.html'))
projects={}
def key(row):return '|'.join(row[:2])
for page in pages:
 s=page.read_text()
 m=re.search(r'function draft\(\)\{visit\((\d+)(?:,true)?\)',s)
 if not m:continue
 row=json.loads(re.search('const data=(.*?),box=document',s)[1])[int(m[1])]
 loc=html.unescape(re.search(r'class="place">.*?</svg>(.*?)</div>',s)[1]).strip()
 fields=[]
 for field in ('choice','purpose','slot'):
  label,content=re.search(r'<label>([^<]+)<(?:select|input)[^>]*id="'+field+r'"[^>]*>(.*?)</label>',s).groups()
  fields.append([html.unescape(label),[html.unescape(x) for x in re.findall('<option>(.*?)</option>',content)]])
 projects[key(row)]=['/'+str(page.parent.relative_to(root))+'/',loc,fields]
print(len(projects))
(root/'enquiries.js').write_text(pathlib.Path('enquiries.js').read_text().replace('PROJECT_MAP',json.dumps(projects)))
for page in pages:
 s=page.read_text()
 if '/enquiries.js' in s:
  page.write_text(s.replace('enquiries.js?v=5','enquiries.js?v=6'))
  continue
 s=re.sub(r'function draft\(\)\{visit\((\d+)(?:,true)?\)',r'function draft(){visit(\1,true)',s)
 s=s.replace('</html>','<script src="/enquiries.js?v=6"></script></html>').replace('Review and copy your message before sending it yourself.','Review your message and add contact details before sending.').replace('and copy your draft. Send it to the sales team','and submit your enquiry').replace('and copy the draft.', 'and send your enquiry.')
 page.write_text(s)
