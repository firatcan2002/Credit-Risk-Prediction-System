import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle

df = pd.read_csv("credit_dataset.csv")

print("Dataset loaded successfully.")
print(df.head())

X = df[["income", "debt", "credit_history", "age"]]

y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print("Model Accuracy:", accuracy)

sample_1 = [[7000, 1000, 1, 35]]
sample_2 = [[1800, 3500, 0, 24]]

prediction_1 = model.predict(sample_1)
prediction_2 = model.predict(sample_2)

print("Sample 1 Prediction:", prediction_1[0])
print("Sample 2 Prediction:", prediction_2[0])

with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully as model.pkl")