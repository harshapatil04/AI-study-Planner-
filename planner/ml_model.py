# planner/ml_model.py
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

def train_confidence_model(df):
    df = df.dropna()

    X = df[["time_spent", "score"]]
    y = df["confidence"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    accuracy = model.score(X_test, y_test)

    return model, accuracy

def predict_confidence(model, time_spent, score):
    prediction = model.predict([[time_spent, score]])
    return round(prediction[0], 2)
