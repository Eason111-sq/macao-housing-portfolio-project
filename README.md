# Macao Housing Intelligence · Portfolio Case Study

CISC7204, University of Macau, Team 03. This personal portfolio extract focuses on two results from the course project. My assigned role was coordinator and liaison, and my presentation section covered housing prices, district declarations and interpretation.

## Research questions

How did Macao’s overall Residential Property Price Index change between the study-period peak and the last observed window? How did the chosen three-step forecast compare with carrying forward the latest known index?

## Data, sources and use

The Residential Property Price Index (RPPI) is published by the Macao Statistics and Census Service (DSEC). The study uses a 2011 base of 100 and rolling three-month windows. The forecasting results come from the Team 03 expanding-window backtest and use 20 common holdout dates. This repository contains four aggregate figures transcribed from the team outputs, an original explanation and plotting code.

The figures identify the statistical measure and its publisher. Consult DSEC for the published official series and its terms. The complete team dataset and code remain with the course submission.

## Methods and findings

1. Compare the July 2018 study-period peak of **270.7** with the September 2026 window ending at **183.3**. The latter is **32.3%** below the peak. This is a two-window comparison of an index.
2. Compare the preselected XGBoost A forecast with a latest-value baseline on common holdout dates. Mean absolute error was **3.18** and **3.55** index points respectively. This comparison applies to the stated forecast horizon and the evaluated holdout dates.

![Comparison of the study-period peak and the final RPPI window](rppi-comparison.png)

![Mean absolute error for XGBoost A and the naive baseline](holdout-mae.png)

## Reproduce the figures

Use Python 3.13. The four aggregate inputs are included in `summary.csv`. From the repository root, run:

```sh
python -m pip install -r requirements.txt
python build_charts.py
```

`build_charts.py` regenerates both PNG files. The portfolio extract covers visualization of these reported results. The course project used additional notebooks and data for the full model workflow.

## Limitations

Adjacent RPPI windows overlap. District-level stamp-duty declarations measure recorded activity and depend on the mix of properties. A lower error for one historical comparison does not establish that the model will outperform the baseline at every horizon or future origin.
