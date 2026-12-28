from pathlib import Path
import pandas as pd

ROLL = "___"
DATA = Path(__file__).resolve().parent / "data" / f"roll_{ROLL}"

sales = pd.___(DATA / "sales.csv")
products = ___
stores = ___

print(len(sales), len(products), len(stores))
print(list(sales.___))
assert products["product_id"].___, "Product lookup must have ONE row per product"
SALES_ROWS = ___
