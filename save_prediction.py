import pickle
import sqlite3
import pandas as pd

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

print("Model loaded successfully.")

income = int(input("Enter income: "))
debt = int(input("Enter debt: "))
credit_history = int(input("Enter credit history (1 = good, 0 = poor/none): "))
age = int(input("Enter age: "))

data = pd.DataFrame([{
    "income": income,
    "debt": debt,
    "credit_history": credit_history,
    "age": age
}])

result = model.predict(data)[0]

print("Prediction result:", result)

conn = sqlite3.connect("credit.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO predictions (income, debt, credit_history, age, result)
VALUES (?, ?, ?, ?, ?)
""", (income, debt, credit_history, age, result))

conn.commit()
conn.close()

print("Prediction saved to credit.db successfully.")