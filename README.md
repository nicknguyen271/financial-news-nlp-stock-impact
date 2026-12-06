# Financial News NLP and Stock-Market Impact

An industry project exploring how financial-news sentiment relates to stock-market behavior. It compares traditional TF-IDF and logistic-regression baselines with FinBERT, using Financial PhraseBank for sentiment experiments and FNSPID news with stock-price data for market-impact, prediction, and robustness analyses.

## Project contents

- `Notebooks/01`–`05`: Financial PhraseBank exploration, preprocessing, sentiment models, and model comparison.
- `Notebooks/06`: Exploratory analysis of FNSPID.
- `Notebooks/07`–`11`: FNSPID sampling and preprocessing, FinBERT scoring, market-impact analysis, predictive modeling, and robustness checks.
- `requirements.txt`: Python dependencies.
- `setup_venv.py` and `SETUP_GUIDE.md`: Environment setup instructions.
- `Notebooks/README.md`: Notebook order, input data locations, methodology notes, and research caveats.

## Setup

Use Python 3.11 or 3.12. From the project root:

```bash
python setup_venv.py
```

Or create an environment manually and install the dependencies:

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Activate `.venv` using the command for your shell, then open the notebooks in Jupyter or VS Code.

## Data

Datasets, downloaded stock-price files, local ClearML configuration, and generated outputs are intentionally not included in this repository. Obtain the datasets according to their respective terms, place the files in the locations described in `Notebooks/README.md`, and configure ClearML locally if needed. Do not commit credentials or private data.

The notebooks retain their saved outputs. Re-run the workflow on your own data before relying on those outputs; see `Notebooks/README.md` for the execution order and research limitations.
