# Upgraded UTS 32040 Industry Project Notebooks

This package contains 11 Jupyter notebooks. Notebooks 01–06 preserve the original algorithms (cleaned notebook outputs only). Notebooks 07–11 include substantive research upgrades. The files are **not executed** and do not contain fabricated research results.

## Installation
1. Back up your existing `Code/Notebooks` and `Code/data/processed` folders. Copy the upgraded notebooks to `Code/Notebooks`.
2. Use your existing Python virtual environment in VS Code. Install any missing packages already listed in your project requirements and notebook setup cells.
3. Place real FNSPID news data at `Code/data/All_external.csv` and extracted ticker prices in `Code/data/full_history/` or `Code/data/stock_prices/`. **Git LFS pointer files will not work.** Notebook 07 requires these inputs.
4. Run notebooks **07 → 08 → 09 → 10 → 11** in order to refresh FNSPID findings. Run **01 → 02 → 03 → 04 → 05** if PhraseBank comparison outputs are missing or need refreshing. Notebook 06 is optional exploratory context.
5. If project location auto-detection fails, set `PROJECT_DIR = Path(r"E:\...\Code")` in the affected notebook.

## Changes
- **07:** Scan the full news CSV, global deduplication, stable hash-priority sampling within up to 30 deterministically selected price-backed tickers, at most 1,000 articles per ticker; save a reproducibility manifest. This is a balanced *within ticker* sample, **not** a statistically representative sample of all FNSPID news/tickers.
- **08:** Score every row from Notebook 07 (`MAX_ROWS=None`), preserving publication time and ticker; batch on CPU/GPU. FinBERT inference may be lengthy and needs a downloaded checkpoint.
- **09:** Use all scored articles, retain conservative next-trading-close alignment, export the exact price history used and a coverage audit. This alignment deliberately omits immediate same-day response.
- **10:** Fit four prediction benchmarks (majority class, sentiment-only, price-only, combined) on chronological splits, using price features from closes strictly before entry date. Export all test predictions and walk-forward model-development validation.
- **11:** Increase date-cluster bootstrap to 2,000 iterations, and save paired accuracy-difference intervals for the sentiment model versus alternatives.

## Important research caveats
- The new data sample and code require rerunning the pipeline; **old performance CSVs no longer describe the upgraded experiment**.
- Broad price files can include ticker collisions, missing or stale adjusted prices, and corporate actions. Inspect the price-source audit and avoid causal claims.
- The current event-time matching uses news before the next available close and measures return afterward; it cannot answer the immediate market reaction question.
- `GAP_DATES` is a conservative chronological guard, not a complete event-time purging proof for every security/horizon. Only one-session labels are modelled by Notebook 10.
- Review price-only feature missingness; high missingness means that particular ticker lacks sufficient price history. The imputation model may conceal this; report it.
- Both PhraseBank 50Agree and AllAgree are used in the original exploration/preprocessing; report which split the actual trained models use. Notebook 08 scores with ProsusAI FinBERT, not automatically the Notebook 04 fine-tuned checkpoint.
- ClearML defaults to `False` in Notebooks 08–11 to avoid credential/setup failures. Turn it back on if you want to log reruns to your ClearML project.

## Report-ready output files
`fnspid_sample_manifest.json`, `fnspid_coverage_audit.csv`, `fnspid_price_history_used.csv`, `fnspid_predictive_model_metrics.csv`, `fnspid_test_predictions.csv`, `fnspid_walk_forward_validation.csv`, `overall_test_robustness.csv`, `test_metrics_by_ticker.csv`, `test_metrics_by_quarter.csv`, `cluster_bootstrap_intervals.csv`, `paired_model_accuracy_intervals.csv`, `horizon_sentiment_return_correlations.csv`.

## Verification performed
Notebook JSON validation and compilation of Python code cells passed. The full end-to-end workflow was **not** run here because the user-uploaded materials do not include the original full FNSPID news and stock price datasets or local model checkpoints. Run the notebooks on your original project machine; inspect every output before including it in the report.
