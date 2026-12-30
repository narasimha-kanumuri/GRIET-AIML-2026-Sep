"""GRIET D05 synthetic CSV generator. Data only; do not modify in class.
Usage: python student/generate_day05.py --roll 42
All domains synthetic. Identical schema, varying values, stable injected defects.
"""
import argparse
import csv
import random
from pathlib import Path

PRODUCTS = [('P01','Snacks',20),('P02','Essentials',35),('P03','Home',75),('P04','Snacks',25),('P05','Home',60),('P06','Essentials',40)]
STORES = [('S01','North'),('S02','South'),('S03','East'),('S04','West')]

def write(path, cols, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        w=csv.writer(f, lineterminator='\n'); w.writerow(cols); w.writerows(rows)

def generate(roll, root=None):
    if not 0 <= roll <= 999999: raise ValueError('Roll must be a number between 0 and 999999')
    rng=random.Random(551000 + roll)
    root = Path(root) if root else Path('data')/f'roll_{roll}'
    root.mkdir(parents=True,exist_ok=True)
    products=[(p,c,price + rng.choice((-2,-1,0,1,2))) for p,c,price in PRODUCTS]
    stores=list(STORES)
    write(root/'products.csv',['product_id','category','unit_price_inr'],products)
    write(root/'stores.csv',['store_id','region'],stores)
    write(root/'station_registry.csv',['station_id','site_name','field_team'],[
        ('ST1','North campus','Team A'),('ST2','Bus depot','Team B'),('ST3','Lake park','Team C')])
    rows=[]
    for i in range(60):
        q=str(rng.randint(1,8))
        if i in (15,28,49): q=''
        elif i in (19,33,52): q='-1'
        elif i in (23,41): q='?'
        elif i==56: q='90'
        elif i in (16,30,57): q=' '+q+' '
        rows.append([f'T{i+1:03}', f'P{(i%6)+1:02}', f'S{((i//3)%4)+1:02}',q])
    raw=rows+[rows[i].copy() for i in (17,35,53)]
    rng.shuffle(raw)
    write(root/'retail_raw.csv',['transaction_id','product_id','store_id','qty_text'],raw)
    # Negative durations: some fixable from timestamps, others not. One duplicate trip.
    bike=[]
    for i in range(40):
        start=360+rng.randrange(10,900)
        true_duration=rng.randint(6,42)
        end=start+true_duration
        reported=true_duration
        if i in (9,21): reported=-true_duration  # reversed subtraction, recover from timestamps
        if i in (16,31): reported=-1             # unknown placeholder: not recoverable w/o an end time
        if i in (16,31): end=''
        if i==35: reported=0                       # implausible; end recorded and can be recovered
        bike.append([f'B{i+1:03}',f'R{(i%4)+1}',start,end,reported])
    bike.append(bike[12].copy());rng.shuffle(bike)
    write(root/'bike_trips.csv',['trip_id','route','start_min','end_min','reported_duration_min'],bike)
    # -999 sensor sentinel; a legitimate negative temperature must survive.
    weather=[]
    for i in range(48):
        temp=round(rng.uniform(-5,34),1)
        if i in (6,17,30,42,45): temp=-999
        elif i == 4: temp=round(-1.5-rng.uniform(0,3),1)  # one real subzero reading for every roll
        weather.append([f'W{i+1:03}',f'ST{(i%3)+1}',f'2026-01-{(i//2)+1:02}',temp])
    rng.shuffle(weather)
    write(root/'weather_raw.csv',['reading_id','station_id','date','temp_c'],weather)
    return root

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--roll',required=True,type=int);ap.add_argument('--output',type=Path,default=None)
    args=ap.parse_args(); path=generate(args.roll,args.output)
    for p in sorted(path.glob('*.csv')): print(f'{p.name}: {sum(1 for _ in p.open())-1} rows')
    print('Synthetic classroom files ready at', path)
