from pathlib import Path
import json
from datetime import date,timedelta
quotes={}
for p in json.loads(Path('prices.json').read_text()):
    n=p['name']
    l=p['inr']/100000
    amount=f'₹{l:g} lakh' if l<100 else f'₹{l/100:g} crore'
    label=(f"{p['bhk']} BHK · " if p['bhk'] else '')+('' if p['kind']=='Advertised' else p['kind']+' ')+amount
    expiry=(date.fromisoformat(p['reviewed'])+timedelta(days=45)).isoformat()
    quotes.setdefault(n,[]).append(dict(amount=p['inr'],bed=p['bhk'],label=label,until=expiry,date=p['reviewed']))
def note(n):
    if n not in quotes:return ''
    items=''.join(f'<li>{p["label"]}</li>' for p in quotes[n])
    return f'<div class="published"><h3>Published price references</h3><ul>{items}</ul><p class="fine">Reviewed 30 Dec 2026. Asking prices and starting prices may exclude fees. Confirm the unit, availability and total price before booking.</p></div>'
