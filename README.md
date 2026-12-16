# Healthcare Insurance Insights

This project analyzes the US Health Insurance dataset (`insurance.csv`, from Kaggle) to explore how a person's age, BMI, sex and region relate to their premium insurance charges. The analysis is done in the Jupyter notebook `Foundations_of_Python_Homework_Labs1-6.ipynb`, which cleans the data, calculates descriptive statistics and correlations, and creates visualizations. Selected results are exported to `data/summary.json` and presented on a small Flask website, so the findings can be viewed in a browser without re-running the analysis.

## Install

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python -m flask --app app run --debug
```

Open the local URL printed in the terminal. Press Ctrl+C to stop the server.

## Test

```bash
python -m unittest -v test_app.py
```

## Features

- **Dashboard (`/`)**: shows the number of records analyzed, a metric card for age, BMI, children and charges (mean, median, standard deviation, minimum and maximum), the two bar charts from the notebook (average charges by age category and by BMI category), and a table of the four correlations with charges, labelled by strength.
- **Findings (`/findings`)**: displays the three evidence-based findings written in the notebook, loaded from `summary.json`.
- **Summary API (`/api/summary`)**: returns the full exported analysis as JSON.
- **Templates and styling**: every page extends a shared `base.html` with site navigation; `static/style.css` keeps the layout readable on wide screens and phones (about 360 px wide) and shows a visible focus outline for keyboard users.
- **Tests**: `test_app.py` checks that every route responds correctly, that both chart images are displayed and load, that all three findings appear, and that all four correlations are shown.

## Project structure

```
app.py                  Flask routes
data/summary.json       Results exported from the notebook
templates/              base.html, index.html, findings.html (Jinja)
static/style.css        Stylesheet
static/generated/       charges_by_age.png, charges_by_bmi.png (from Questions 4.1 and 4.2)
test_app.py             Route tests
```
