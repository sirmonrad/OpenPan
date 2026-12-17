"""One-off USD mechanical body model. No implicit zero prices."""
import argparse
import csv
from decimal import Decimal as D
from pathlib import Path

HERE=Path(__file__).parent
TARGET=D('500')
# Alternate whole-line estimates for the one-off trial, including finishing.
# Unchanged common parts retain 0.7 quantities and per-unit ranges.
PLAN={
    'A01':(25,65,'In-house opaque print then ream and check datum'),
    'A02':(10,30,'Plain back without controls or standoffs'),
    'A03':(25,75,'Two flat sheets cut and finished together'),
    'A04':(10,35,'Nest the plate with the gate sheets and polish separately'),
    'A11':(4,15,'Use part-off from POM roller stock'),
    'A19':(2,12,'Four M2.5 x 8 screws with 4.5 mm maximum head diameter'),
    'A13':(6,18,'Print all four at once and finish running surfaces'),
    'B01':(10,35,'Cut flat blank after donor measurement'),
    'B02':(15,50,'Turn from tube only after receiver review'),
    'B05':(25,85,'Provisional joint hardware and independent support allowance')
}
SKIP={'A16','A17','A21','B03','B08'}


def plans():
    with (HERE.parent/'build07'/'bom.csv').open() as f:
        for r in csv.DictReader(f):
            key=r['id']
            if key[0] not in 'AB' or key in SKIP:
                continue
            n=int(r['qty'])
            if key in PLAN:
                lo,hi,note=PLAN[key]
                lo,hi=D(lo),D(hi)
            else:
                lo,hi=(D(r['usd_each_'+v])*n for v in ['low','high'])
                note='0.7 '+r['basis']
            yield key,{'A01':'Plain chassis with revised M2.5 pilots','A02':'Plain door with idler cheeks','A03':'Gate sheet pair','A19':'M2.5 gate fastener set'}.get(key,r['description']),note,lo,hi


def calculate(rows,prices):
    if set(prices) != {r[0] for r in rows}|{'extras'}:
        raise ValueError('Missing or unexpected ID')
    subtotal=sum((v for v in prices.values() if v is not None),D(0))
    missing=[k for k,v in prices.items() if v is None]
    for v in prices.values():
        if v is not None and (not v.is_finite() or v<0):
            raise ValueError('Expected finite non-negative USD amounts')
    status='INCOMPLETE' if missing else ('BELOW' if subtotal<TARGET else 'AT OR ABOVE')
    return subtotal,missing,status


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('worksheet',nargs='?',type=Path,default=HERE/'quotes.csv')
    parser.add_argument('--init',action='store_true',help='Create a new blank sheet without overwriting existing files')
    args=parser.parse_args()
    rows=list(plans())
    if args.init:
        with args.worksheet.open('x',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['id','group','assumption','plan_low_usd','plan_high_usd','actual_line_usd','evidence'])
            for row in rows:
                w.writerow([*row,'',''])
            w.writerow(['extras','Unallocated freight, tax, setup, scrap, tooling and paid labour','Do not duplicate line charges','','','',''])
    with args.worksheet.open() as f:
        actual={}
        for r in csv.DictReader(f):
            key=r['id']
            if key in actual:
                raise ValueError('Duplicate ID '+key)
            amount=r['actual_line_usd'].strip()
            if amount and not r['evidence'].strip():
                raise ValueError('Missing source or reuse note for '+key)
            actual[key]=D(amount) if amount else None
    low=sum(row[3] for row in rows)
    high=sum(row[4] for row in rows)
    print(f'Planning range USD {low:.2f} to {high:.2f}. Midpoint {(low+high)/2:.2f} before extras.')
    total,missing,status=calculate(rows,actual)
    print(f'Entered USD {total:.2f}. {status} relative to USD {TARGET}.')
    if missing:
        print('Missing',', '.join(missing))
    else:
        print(f'Headroom USD {TARGET-total:.2f}')
