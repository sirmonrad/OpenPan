"""Cross-check BOM with both neutral assemblies and regenerate cost roll-up."""
from pathlib import Path
from decimal import Decimal
from collections import Counter
import csv
import re

root = Path(__file__).parent
rows = list(csv.DictReader((root/'bom.csv').open()))
sources = {r['source'] for r in csv.DictReader((root/'sources.csv').open())}
names = Counter(name for r in rows for name in r['objects'].split())
assert len(names)==51 and all(n == 1 for n in names.values())
for file in ('panorama','standard'):
    step = (root.parent/'compact'/'out'/(file+'.step')).read_text()
    actual = Counter(re.findall(r"= PRODUCT\('([^']+)'",step))
    del actual['OpenPan06']
    assert names == actual, (names-actual,actual-names)
assert len({r['id'] for r in rows}) == len(rows)
for r in rows:
    assert None not in r and all(s in sources for s in r['source'].split('+')),r
    assert int(r['qty'])>0 and (not r['objects'] or len(r['objects'].split())==int(r['qty']))
    if r['basis']=='quote':
        assert not r['usd_each_low'] and not r['usd_each_high']
    else:
        assert Decimal(r['usd_each_high'])>=Decimal(r['usd_each_low'])>=0
with (root/'budget.csv').open('w',newline='') as stream:
    out=csv.writer(stream,lineterminator='\n')
    out.writerow(['scope','priced_line_count','subtotal_low_USD','subtotal_high_USD','unpriced_ids'])
    for stage in ['back','optics','bench','masks','finder','panel','first-roll','all']:
        selected=[r for r in rows if stage=='all' or stage==r['stage'] or
                  (stage=='first-roll' and r['stage'] in ('back','optics','bench'))]
        priced=[r for r in selected if r['basis']!='quote']
        totals=[sum(int(r['qty'])*Decimal(r['usd_each_'+bound]) for r in priced)
                for bound in ('low','high')]
        out.writerow([stage,len(priced),*totals,' '.join(r['id'] for r in selected if r not in priced)])
print(len(rows),'lines, 51 unique CAD objects, two STEP matches')
