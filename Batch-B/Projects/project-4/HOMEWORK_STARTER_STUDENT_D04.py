#!/usr/bin/env python3
"""STUDENT HOMEWORK: framework ONLY. Do not edit target CSVs."""
import argparse
from pathlib import Path
import pandas as pd


def main(folder):
    folder = Path(folder)
    visits = pd.read_csv(folder / 'hospital_opd.csv')
    given_depts = pd.read_csv(folder / 'expected_department_summary.csv')
    given_slot = pd.read_csv(folder / 'expected_busiest_slot.csv')
    print('Loaded visits:', len(visits), 'columns:', visits.columns.tolist())
    print('Target schema:', given_depts.columns.tolist(), given_slot.columns.tolist())
    # TODO 1: Group visits by Department; calculate visit count and total fees.
    # TODO 2: Find busiest Slot; use alphabetically first Slot in an exact tie.
    # TODO 3: Compare your output tables to each given target via assertions.
    # TODO 4: Prove two invariants (visit count + total fee reconciliation).
    # TODO 5: Explain count vs fee sum, and revenue vs profit, in separate markdown.
    print('Complete the five TODOs; the starter is not a finished solution.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data-dir', default='data/homework')
    args = parser.parse_args()
    main(args.data_dir)
