"""GRIET Day 05 class reference, standalone: synthesizes retail CSVs for the chosen roll.
Run: python day5_class_program.py --roll 42  (requires pandas, numpy)
Source policy: Day 05 v3.0 teacher/common.py repair; same source retail generation algorithm.
"""
import argparse
import csv
import random
from pathlib import Path
import pandas as pd
import numpy as np

# M01 — Reproduce the class retail data; originals are never edited by repair.
def make_retail(roll):
    if not 0 <= roll <= 999999:
        raise ValueError('Roll must be between 0 and 999999')
    rng = random.Random(551000 + roll)
    out = Path('day05_onehour') / f'roll_{roll}'  # preserve full-day data/roll_* fixtures
    out.mkdir(parents=True, exist_ok=True)
    products_base = [('P01','Snacks',20),('P02','Essentials',35),('P03','Home',75),
                     ('P04','Snacks',25),('P05','Home',60),('P06','Essentials',40)]
    products = [(p,c,price + rng.choice((-2,-1,0,1,2))) for p,c,price in products_base]
    stores = [('S01','North'),('S02','South'),('S03','East'),('S04','West')]
    rows = []
    for i in range(60):
        q = str(rng.randint(1,8))
        if i in (15,28,49): q = ''
        elif i in (19,33,52): q = '-1'
        elif i in (23,41): q = '?'
        elif i == 56: q = '90'
        elif i in (16,30,57): q = ' ' + q + ' '
        rows.append([f'T{i+1:03}', f'P{(i%6)+1:02}', f'S{((i//3)%4)+1:02}', q])
    raw = rows + [rows[i].copy() for i in (17,35,53)] 
    rng.shuffle(raw)
    for name,columns,values in [
        ('products',['product_id','category','unit_price_inr'],products),
        ('stores',['store_id','region'],stores),
        ('retail_raw',['transaction_id','product_id','store_id','qty_text'],raw)]:
        dest=out/f'{name}.csv'
        with dest.open('w',newline='',encoding='utf-8') as f:
            writer=csv.writer(f,lineterminator='\n')
            writer.writerow(columns)
            writer.writerows(values)
    return out

# M02 — Revision: solve the trustworthy first twelve sales with join and group.
def baseline(folder):
    original=pd.read_csv(folder/'retail_raw.csv', dtype=str, keep_default_na=False)
    products=pd.read_csv(folder/'products.csv')
    stores=pd.read_csv(folder/'stores.csv')

    ids=[f'T{i+1:03}' for i in range(12)]
    first=original.loc[original.transaction_id.isin(ids)].copy()
    first['qty']=first.qty_text.astype(int) 
    first=first.merge(products,on='product_id',validate='many_to_one')
    first=first.merge(stores,on='store_id',validate='many_to_one')
    first['revenue_inr']=first.qty*first.unit_price_inr

    assert len(first)==12 and first.transaction_id.is_unique

    by_region=first.groupby('region').revenue_inr.sum()

    assert by_region.sum()==first.revenue_inr.sum()

    return first,by_region

# M03 — A policy for copies, unknowns and suspicious but unproven extremes.
def classify_sales(folder):
    raw=pd.read_csv(folder/'retail_raw.csv')

    for _,same_id in raw.groupby('transaction_id'):
        assert len(same_id.drop_duplicates())==1, 'Conflicting same-ID payload: stop!'

    duplicate=raw.duplicated('transaction_id', keep='first')
    unique=raw.loc[~duplicate].copy()
    unique['qty']=pd.to_numeric(unique.qty_text.astype('string').str.strip(), errors='coerce')
    unique.loc[unique.qty.eq(-1), 'qty']=np.nan  # documented placeholder, not a sale
    unknown=unique.qty.isna()
    known=unique.dropna(subset=['qty']).copy()  # for validation, not original deletion
    unique['audit_note']=pd.Series(pd.NA,index=unique.index,dtype='string')
    unique.loc[unknown,'audit_note']='quantity unknown; seek receipt'
    unique['audit_note']=unique.audit_note.fillna('numeric candidate; check extreme')

    q1=known.qty.quantile(.25)
    q3=known.qty.quantile(.75)

    iqr=q3-q1
    lower=q1-1.5*iqr
    upper=q3+1.5*iqr

    flagged=known.qty.lt(lower) | known.qty.gt(upper)
    held=known.loc[flagged].copy()
    accepted=known.loc[~flagged].copy()

    assert len(raw)==len(unique)+int(duplicate.sum())
    assert len(unique)==int(unknown.sum())+len(held)+len(accepted)

    return dict(raw=raw,unique=unique,duplicate=duplicate,unknown=unknown,
                held=held,accepted=accepted,lower=lower,upper=upper)

# M04 — Accept only supported rows; match one product and store per event.
def accepted_report(folder,audit):
    products=pd.read_csv(folder/'products.csv')
    stores=pd.read_csv(folder/'stores.csv')

    assert products.product_id.is_unique and stores.store_id.is_unique
    accepted=audit['accepted']
    joined=accepted.merge(products,on='product_id',how='left',validate='many_to_one',indicator=True)

    assert joined['_merge'].eq('both').all()
    joined=joined.drop(columns='_merge').merge(stores,on='store_id',how='left',validate='many_to_one',indicator=True)

    assert joined['_merge'].eq('both').all()
    joined=joined.drop(columns='_merge')

    assert len(joined)==len(accepted) and joined.transaction_id.is_unique
    joined['revenue_inr']=joined.qty*joined.unit_price_inr
    summary=joined.groupby(['region','category'],as_index=False).agg(
        transactions=('transaction_id','count'),revenue_inr=('revenue_inr','sum'))
    
    assert np.isclose(summary.revenue_inr.sum(),joined.revenue_inr.sum())

    return joined,summary

# M05 — Visible evidence: labelled regional totals with a limitation.
def run(roll):
    folder=make_retail(roll)
    first,old_totals=baseline(folder)
    audit=classify_sales(folder)
    detail,summary=accepted_report(folder,audit)
    print('ROLL',roll,'REVISION ROWS',len(first),'REVISION INR',int(old_totals.sum()))
    print('RAW',len(audit['raw']),'EXACT COPIES',int(audit['duplicate'].sum()),
          'UNIQUE',len(audit['unique']),'UNKNOWN',int(audit['unknown'].sum()),
          'HELD',len(audit['held']),'ACCEPTED',len(audit['accepted']))
    print('IQR FENCES',audit['lower'],audit['upper'])
    print('ACCEPTED INR',int(detail.revenue_inr.sum()))
    print(summary.to_string(index=False))
    print('LIMITATION: unknown quantities and held extreme are excluded, not zero sales.')
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except ImportError:
        print('OPTIONAL CHART: matplotlib not installed; table and checks are complete')
    else:
        region=detail.groupby('region').revenue_inr.sum().sort_index()
        ax=region.plot.bar(color='#267c9a')
        ax.set_title('Accepted retail revenue by region')
        ax.set_xlabel('Region')
        ax.set_ylabel('Revenue (INR)')
        fig=ax.get_figure()
        fig.tight_layout()
        target=folder/'d05_accepted_revenue.png'
        fig.savefig(target,dpi=120)
        plt.close(fig)
        print('CHART',target)
    return audit,summary

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--roll',type=int,default=42)
    args=parser.parse_args()
    run(args.roll)
