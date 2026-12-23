"""Day 04 data-only generator. Python 3.11+ stdlib; no network access.
Usage: python student/generate_day04.py --roll 42
All domains use the same schema for every roll; values differ by roll.
"""
import argparse
import csv
import hashlib
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rng_for(roll, domain):
    token = hashlib.sha256(f"GRIET-D04-v1|{roll}|{domain}".encode()).digest()
    return random.Random(int.from_bytes(token[:8], 'big'))

def emit(folder, name, headers, rows):
    with (folder / name).open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)

def generate(roll, base=ROOT / 'data'):
    if not str(roll).strip() or '/' in str(roll) or '\\' in str(roll) or '..' in str(roll):
        raise ValueError('Roll must be a nonempty identifier without path punctuation')
    dest = base / f'roll_{roll}'
    dest.mkdir(parents=True, exist_ok=True)
    products = [('P01','Rice','Essentials',60), ('P02','Tea','Essentials',90),
                ('P03','Biscuits','Snacks',120), ('P04','Juice','Snacks',160),
                ('P05','Lamp','Home',240), ('P06','Mat','Home',300)]
    stores = [('S01','Ameerpet','North'),('S02','Kukatpally','West'),
              ('S03','Dilsukhnagar','East'),('S04','Mehdipatnam','South')]
    emit(dest,'products.csv',['product_id','product_name','category','unit_price'], products)
    emit(dest,'stores.csv',['store_id','store_name','region'], stores)
    r = rng_for(roll,'sales')
    sales = []
    for store in stores:
        for product in products:
            for j in range(2):
                sales.append([f'A{len(sales)+1:03}', f'2026-12-{1+r.randrange(20):02}',
                              store[0],product[0],r.randint(1,5)])
    r.shuffle(sales)
    emit(dest,'sales.csv',['sale_id','sale_date','store_id','product_id','units'],sales)
    teams = ['Falcons','Titans','Royals','Strikers']
    players = [(f'PL{i+1:02}',f'Player {i+1:02}',teams[i//3]) for i in range(12)]
    emit(dest,'ipl_players.csv',['player_id','player_name','team'],players)
    r = rng_for(roll,'ipl')
    innings = [[f'M{j+1:02}',p[0],r.randint(0,90)] for j in range(3) for p in players]
    r.shuffle(innings)
    emit(dest,'ipl_innings.csv',['match_id','player_id','runs'],innings)
    fees = rng_for(roll,'opd_fees')
    doctors = [('D01','General',fees.randrange(250,360,10)),
               ('D02','General',fees.randrange(300,420,10)),
               ('D03','ENT',fees.randrange(400,520,10)),
               ('D04','ENT',fees.randrange(450,580,10)),
               ('D05','Ortho',fees.randrange(550,690,10)),
               ('D06','Ortho',fees.randrange(600,750,10))]
    emit(dest,'opd_doctors.csv',['doctor_id','department','fee_rupees'],doctors)
    r = rng_for(roll,'opd')
    visits = [[f'V{n+1:03}',d[0],f'2026-12-{1+r.randrange(20):02}',r.randint(10,45)]
              for n,d in enumerate([d for d in doctors for _ in range(5)])]
    r.shuffle(visits)
    emit(dest,'opd_visits.csv',['visit_id','doctor_id','visit_date','duration_minutes'],visits)
    print(f'Data generated: {dest}')
    for name, count in [('sales',48),('products',6),('stores',4),('ipl_players',12),('ipl_innings',36),('opd_doctors',6),('opd_visits',30)]:
        print(f'{name}.csv: {count} rows')
    return dest

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--roll',required=True,help='Your roll number; use 42 for teacher demo')
    a=p.parse_args()
    generate(a.roll)
