"""GRIET D04 one-hour reference: Sales project, faithful to full-day v3.0 data schema."""
import argparse
import csv
import hashlib
import random
from pathlib import Path

import matplotlib
matplotlib.use('Agg')  # produce PNG without opening a window
import matplotlib.pyplot as plt
import pandas as pd


def rng_for(roll, domain):
    token = hashlib.sha256(f"GRIET-D04-v1|{roll}|{domain}".encode()).digest()
    return random.Random(int.from_bytes(token[:8], 'big'))


def write_csv(folder, name, headers, rows):
    with (folder / name).open('w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def ensure_data(roll, base):
    """Exact source-v3 generator values/seed family and all seven CSV schemas."""
    if not str(roll).strip() or '/' in str(roll) or '\\' in str(roll) or '..' in str(roll):
        raise ValueError('Roll must be nonempty and cannot contain path punctuation')
    dest = base / f'roll_{roll}'
    dest.mkdir(parents=True, exist_ok=True)
    products = [('P01','Rice','Essentials',60), ('P02','Tea','Essentials',90),
                ('P03','Biscuits','Snacks',120), ('P04','Juice','Snacks',160),
                ('P05','Lamp','Home',240), ('P06','Mat','Home',300)]
    stores = [('S01','Ameerpet','North'),('S02','Kukatpally','West'),
              ('S03','Dilsukhnagar','East'),('S04','Mehdipatnam','South')]
    write_csv(dest,'products.csv',['product_id','product_name','category','unit_price'],products)
    write_csv(dest,'stores.csv',['store_id','store_name','region'],stores)
    r = rng_for(roll, 'sales')
    sales = []
    for store in stores:
        for product in products:
            for j in range(2):
                sales.append([f'A{len(sales)+1:03}',f'2026-12-{1+r.randrange(20):02}',
                              store[0],product[0],r.randint(1,5)])
    r.shuffle(sales)
    write_csv(dest,'sales.csv',['sale_id','sale_date','store_id','product_id','units'],sales)

    #IPL
    teams = ['Falcons','Titans','Royals','Strikers']
    players = [(f'PL{i+1:02}',f'Player {i+1:02}',teams[i//3]) for i in range(12)]
    write_csv(dest,'ipl_players.csv',['player_id','player_name','team'],players)
    r = rng_for(roll,'ipl')
    innings = [[f'M{j+1:02}',p[0],r.randint(0,90)] for j in range(3) for p in players]
    r.shuffle(innings)
    write_csv(dest,'ipl_innings.csv',['match_id','player_id','runs'],innings)

    #Doc
    fees = rng_for(roll,'opd_fees')
    doctors = [('D01','General',fees.randrange(250,360,10)),
               ('D02','General',fees.randrange(300,420,10)),
               ('D03','ENT',fees.randrange(400,520,10)),
               ('D04','ENT',fees.randrange(450,580,10)),
               ('D05','Ortho',fees.randrange(550,690,10)),
               ('D06','Ortho',fees.randrange(600,750,10))]
    write_csv(dest,'opd_doctors.csv',['doctor_id','department','fee_rupees'],doctors)
    r = rng_for(roll,'opd')
    visits = [[f'V{n+1:03}',d[0],f'2026-12-{1+r.randrange(20):02}',r.randint(10,45)]
              for n,d in enumerate([d for d in doctors for _ in range(5)])]
    r.shuffle(visits)
    write_csv(dest,'opd_visits.csv',['visit_id','doctor_id','visit_date','duration_minutes'],visits)
    return dest


def main(roll='42', base=Path('data')):
    folder = ensure_data(roll, base)

    sales = pd.read_csv(folder / 'sales.csv')
    products = pd.read_csv(folder / 'products.csv')
    stores = pd.read_csv(folder / 'stores.csv')

    assert (len(sales),len(products),len(stores)) == (48,6,4)
    assert sales['sale_id'].is_unique, " Hi "
    assert products['product_id'].is_unique and stores['store_id'].is_unique

    print('M01 sources: sales=48, products=6, stores=4; sale IDs unique')

    # M02 best prior approach: filter units per product; multiply by its one price.

    prior_rows = []
    for _, product in products.iterrows():
        units = int(sales.loc[sales['product_id'] == product['product_id'], 'units'].sum())
        prior_rows.append((product['product_id'], units, units * int(product['unit_price'])))

    prior = pd.DataFrame(prior_rows,columns=['product_id','units','revenue'])
    assert int(prior['units'].sum()) == int(sales['units'].sum())

    print('M02 old-tool product revenues:', prior.sort_values('product_id')['revenue'].tolist())
    print('M02 old-tool grand INR:', int(prior['revenue'].sum()))

    # M03: retain sale events and attach exactly one product and store record each.
    with_product = sales.merge(products,on='product_id',how='left',
                               validate='many_to_one',indicator=True)
    
    assert len(with_product) == len(sales) and (with_product['_merge'] == 'both').all()
    
    with_product = with_product.drop(columns=['_merge'])
    enriched = with_product.merge(stores,on='store_id',how='left',
                                  validate='many_to_one',indicator=True)
    
    assert len(enriched) == len(sales) and enriched['sale_id'].is_unique
    assert (enriched['_merge'] == 'both').all()

    enriched = enriched.drop(columns=['_merge'])
    enriched['revenue'] = enriched['units'] * enriched['unit_price']

    assert enriched['revenue'].notna().all()
    assert int(enriched['revenue'].sum()) == int(prior['revenue'].sum())

    print('M03 joined rows / IDs / INR:',len(enriched),enriched['sale_id'].nunique(),
          int(enriched['revenue'].sum()))

    # Teacher-only live diagnostic probe, not part of the final business data.
    probe = pd.DataFrame([{'sale_id':'PROBE','sale_date':'2026-12-01',
                           'store_id':'S99','product_id':'P01','units':1}])
    extra = pd.concat([sales,probe],ignore_index=True)
    inner = extra.merge(stores,on='store_id',how='inner')
    left = extra.merge(stores,on='store_id',how='left',indicator=True)
    assert (len(extra),len(inner),len(left)) == (49,48,49)
    print('M03 probe input / inner / left / left_only:',len(extra),len(inner),
          len(left),int((left['_merge']=='left_only').sum()))

    # M04: bucket by region x category; measure currency and units, not row count.
    grouped = (enriched.groupby(['region','category'],as_index=False)
               .agg(units=('units','sum'),revenue=('revenue','sum'))
               .sort_values(['region','category']).reset_index(drop=True))
    
    assert len(grouped) == 12
    assert int(grouped['units'].sum()) == int(sales['units'].sum())
    assert int(grouped['revenue'].sum()) == int(enriched['revenue'].sum())

    ranked = (grouped.sort_values(['region','revenue','category'],
                                  ascending=[True,False,True])
              .drop_duplicates('region').sort_values('region'))
    
    assert len(ranked) == 4

    print('M04 East categories:',grouped.loc[grouped['region']=='East',
                                           ['category','revenue']].values.tolist())
    print('M04 East winner:',ranked.loc[ranked['region']=='East','category'].iloc[0])

    # M05: pivot the same checked groups; plot region total bar chart.
    pivot = (enriched.pivot_table(index='region',columns='category',
                                  values='revenue',aggfunc='sum',fill_value=0)
             .sort_index().sort_index(axis=1))
    
    assert pivot.shape == (4,3)
    assert int(pivot.to_numpy().sum()) == int(enriched['revenue'].sum())

    region_totals = pivot.sum(axis=1)
    fig, ax = plt.subplots(figsize=(7,4))
    region_totals.plot.bar(ax=ax,color='#2979b9')
    ax.set(title='D04 synthetic revenue by region',xlabel='Region',ylabel='Revenue (INR)')
    fig.tight_layout()
    target = folder / 'd04_revenue_by_region.png'
    fig.savefig(target,dpi=130)
    plt.close(fig)

    assert target.stat().st_size > 1000

    print('M05 region totals INR:',region_totals.to_dict())
    print('M05 pivot total INR:',int(pivot.to_numpy().sum()))
    print('M05 saved:',target)
    return grouped, pivot


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--roll',default='42')
    args = parser.parse_args()
    main(args.roll)
