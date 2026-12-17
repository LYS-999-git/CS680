# Detecting Errors in LLM-Generated SQL Using Structural and Mismatch Features

Code for the CS680 final project. A detector predicts whether SQL written by Qwen2.5-Coder-1.5B-Instruct is correct, using only the question, the database schema and the SQL text. It never executes the SQL.

## Notebooks, in running order

| # | Notebook | What it does | Report |
|---|---|---|---|
| 1 | `data_preparation.ipynb` | Generates the SQL with Qwen, executes it to create the labels, makes the splits | 3.2 |
| 2 | `features.ipynb` | Computes the feature groups D1, S, M, K and E | 3.3 |
| 3 | `train_detectors.ipynb` | Trains LogReg, MLP and GradBoost on the 9 designs; chooses settings and thresholds on validation | 3.4, 3.5 |
| 4 | `finetune.ipynb` | Fine-tunes MiniLM and ModernBERT (comparison, 3 seeds each) | 3.4 |
| 5 | `final_test.ipynb` | Runs the final test once and reports all 29 results | 4, appendix |
| 6 | `report_analysis.ipynb` | Bootstrap intervals, data of Figures 2 and 3, analysis of the main detector and of its errors | 3.2, 3.3, 3.5, 4 |

`inspect_spider.py` is a small helper that prints the Spider training questions. It is not needed for the results.

The notebooks contain their saved outputs, so the results can be read without running anything.

## Names in the code and in the report

| Code | Report |
|---|---|
| `scale` | kappa, the factor for the handcrafted features |
| `wrong_called_correct` | FAR, the share of wrong queries that are accepted |
| `correct_accepted` | TAR, the share of correct queries that are accepted |
| `threshold`, `strict_threshold` | normal and strict threshold |
| layer 1 / layer 2 | all queries / schema-valid queries |

## Data

The data files are not included because of their size. To run the notebooks, put the Spider dataset (https://yale-lily.github.io/spider) next to them, in a folder called `spider_data/` with:

- `train_spider.json`, `dev.json`, `test.json`
- `tables.json`, `test_tables.json`
- `database/` and `test_database/` (the SQLite files)

The other files (`qwen_*.jsonl`, `*_features.csv`, `embeddings.npz`, `validation_results*.csv`, `finetune/`, `test_results.csv`, `thr.csv`, `roc.csv`) are created by the notebooks. Figure 2 is drawn in LaTeX from `thr.csv` and `roc.csv`.

In notebook 1, the training questions were generated in several runs. The loop shows the range of the last run; a comment there explains how to generate all of them.

## Environment

Python 3.12 with: numpy 2.5.5, pandas 3.1.1, scipy 1.18.1, scikit-learn 1.10.0, sqlglot 30.40.0, sentence-transformers 6.3.0, torch 2.15.0, transformers 5.24.1.
