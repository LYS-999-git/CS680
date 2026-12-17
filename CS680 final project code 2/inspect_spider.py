# Small helper: print the Spider training questions with their database and reference SQL.
# Not needed to reproduce the results.
from pathlib import Path

import pandas as pd

data_path = Path(__file__).resolve().parent / "spider_data" / "train_spider.json"
spider = pd.read_json(data_path)
table = spider[["db_id", "question", "query"]]

print(table.to_string(index=False, justify="left"))
