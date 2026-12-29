"""GRIET Project 4 IPL independent sprint: separate unlock; solution not for open tier."""
from pathlib import Path
import pandas as pd


def main(roll='42', base=Path('data')):
    folder = base / f'roll_{roll}'
    innings = pd.read_csv(folder / 'ipl_innings.csv')
    players = pd.read_csv(folder / 'ipl_players.csv')
    assert len(innings) == 36 and len(players) == 12
    assert players['player_id'].is_unique
    enriched = innings.merge(players,on='player_id',how='left',
                              validate='many_to_one',indicator=True)
    assert len(enriched) == len(innings)
    assert (enriched['_merge']=='both').all()
    totals = (enriched.groupby(['team','player_id','player_name'],as_index=False)
              .agg(total_runs=('runs','sum')))
    assert len(totals) == 12
    assert int(totals['total_runs'].sum()) == int(innings['runs'].sum())
    sorted_players = totals.sort_values(['team','total_runs','player_id'],
                                         ascending=[True,False,True])
    winners = (sorted_players.drop_duplicates('team')
               [['team','player_id','player_name','total_runs']]
               .sort_values('team').reset_index(drop=True))
    assert len(winners) == 4 and winners['team'].is_unique
    print(winners.to_string(index=False))
    print('Integrity: innings',len(innings),'distinct player totals',len(totals),
          'winners',len(winners),'all runs',int(totals['total_runs'].sum()))
    return winners


if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--roll',default='42')
    main(parser.parse_args().roll)