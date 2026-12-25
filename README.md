# Credit risk prediction demo

A small Flask application that takes four inputs from a web form, runs a scikit-learn classifier, and saves the result in SQLite. I built it to practice connecting a web request to a model and a database.

[Flask route](app.py) · [Training script](train_model.py) · [Database schema](create_database.py) · [HTML form](templates/index.html)

## How a prediction works

1. The user enters income, debt, credit history, and age in the [form](templates/index.html).
2. The Flask route reads the four values as integers and builds a one-row pandas DataFrame with the same columns used during training.
3. A random forest predicts one of the two labels in the example data, `safe` or `risky`.
4. The route inserts the inputs and label into the SQLite `predictions` table using a parameterized query. It then renders the result on the same page.

## Run locally

Use a fresh clone and example inputs only. The development server runs in debug mode, and the app stores submitted values on disk.

```sh
git clone https://github.com/firatcan2002/Credit-Risk-Prediction-System.git
cd Credit-Risk-Prediction-System
python -m venv .venv
```

Activate the environment with `.\.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` in Bash. From the project root, run the following commands in order.

```sh
python -m pip install -r requirements.txt
python create_database.py
python train_model.py
python app.py
```

The database script creates `credit.db` locally. Training writes a new `model.pkl` over the copy in the fresh clone. Train before launching so the model uses the scikit-learn version installed in your environment. The dependencies in [requirements.txt](requirements.txt) are currently unpinned.

Open [the local app](http://127.0.0.1:5000/). Keep the server on your own machine and use only a model you trained or trust.

## Check the full request path

Submit these example values once.

| Income | Debt | Credit history | Age |
| ---: | ---: | --- | ---: |
| 7000 | 1000 | Good (1) | 35 |

The page should display a prediction. In a second terminal, from the same directory, check the most recent database row.

```sh
python -c "import sqlite3 as db; print(db.connect('credit.db').execute('SELECT income, debt, credit_history, age, result FROM predictions ORDER BY id DESC LIMIT 1').fetchone())"
```

The first four values should match the form. The final value should match the displayed label, ignoring capitalization. This is a manual check. The repository has no automated test suite yet.

## Dataset and limitations

The [example dataset](credit_dataset.csv) contains **30 rows** with 16 `safe` and 14 `risky` labels. The [training script](train_model.py) uses 100 trees, an 80/20 split, and a random seed of 42. That leaves only six rows for evaluation. A single different prediction changes the measured accuracy by about 17 percentage points.

This is an educational software integration exercise. The small dataset cannot establish performance on real applicants. Do not use this demo for lending decisions or enter personal financial information.
