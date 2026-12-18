# Multiple Linear Regression

Two regression studies using mobile phone prices and rice production data from Sumatra.

## Start here

[Open `Percobaan_Padi.ipynb`](Percobaan_Padi.ipynb)

The linked notebook focuses on rice production. Open the [mobile price notebook](Latihan_mobilePrice.ipynb) for a second regression task with different predictors and units.

## Check the data before training

Run `python check_data.py` with Python 3.9 or newer. The check uses only the standard library and leaves the files unchanged.

The rice notebook predicts `Produksi` for a province and year. Duplicate province-year records would give those observations extra weight. For future-year evaluation, reserve later years as a holdout. The mobile notebook uses `Price`. Keep the corresponding scalers and models together.

## Notebook setup

Open the notebook in Jupyter with a Python kernel. Check its imports and dataset paths before running cells in order. Keep the original data files unchanged.
