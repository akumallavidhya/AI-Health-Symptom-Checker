import pandas as pd
from sklearn.tree import DecisionTreeClassifier


def train_model():
    df = pd.read_csv("dataset.csv")

    X = df.drop("Disease", axis=1)
    y = df["Disease"]

    model = DecisionTreeClassifier()
    model.fit(X, y)

    return model


def predict_disease(symptoms):
    model = train_model()

    prediction = model.predict([symptoms])[0]

    probabilities = model.predict_proba([symptoms])[0]

    confidence = round(max(probabilities) * 100, 2)

    return prediction, confidence