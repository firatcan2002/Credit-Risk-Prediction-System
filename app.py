from flask import Flask, render_template, request
import sqlite3
import pickle
import pandas as pd

app = Flask(__name__)

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        income = int(request.form["income"])
        debt = int(request.form["debt"])
        credit_history = int(request.form["credit_history"])
        age = int(request.form["age"])

        data = pd.DataFrame([{
            "income": income,
            "debt": debt,
            "credit_history": credit_history,
            "age": age
        }])

        result = model.predict(data)[0]

        conn = sqlite3.connect("credit.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO predictions
        (income, debt, credit_history, age, result)
        VALUES (?, ?, ?, ?, ?)
        """, (income, debt, credit_history, age, result))

        conn.commit()
        conn.close()

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)