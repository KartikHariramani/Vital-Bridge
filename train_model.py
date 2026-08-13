
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from joblib import dump

RNG = np.random.default_rng(42)
N = 1200

def train_and_save_model():
    RNG = np.random.default_rng(42)
    N = 1200

    rows = []
    labels = []

    for _ in range(N):
        cls = RNG.choice(["Stable", "Attention Required", "Critical Trend"], p=[0.45, 0.35, 0.20])
        if cls == "Stable":
            hr = RNG.normal(78, 9)
            spo2 = RNG.normal(98, 1.2)
            sbp = RNG.normal(120, 12)
            dbp = RNG.normal(75, 8)
            etco2 = RNG.normal(35, 3.5)
            rr = RNG.normal(15, 3)
        elif cls == "Attention Required":
            hr = RNG.normal(100, 14)
            spo2 = RNG.normal(94, 2.2)
            sbp = RNG.normal(105, 15)
            dbp = RNG.normal(66, 9)
            etco2 = RNG.normal(43, 5)
            rr = RNG.normal(21, 5)
        else:
            hr = RNG.normal(125, 20)
            spo2 = RNG.normal(88, 3.5)
            sbp = RNG.normal(85, 18)
            dbp = RNG.normal(53, 11)
            etco2 = RNG.normal(51, 7)
            rr = RNG.normal(28, 7)

        rows.append([hr, spo2, sbp, dbp, etco2, rr])
        labels.append(cls)

    cols = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]
    df = pd.DataFrame(rows, columns=cols)
    df["SpO2"] = df["SpO2"].clip(70, 100)
    for c in ["HR", "SBP", "DBP", "EtCO2", "RR"]:
        df[c] = df[c].clip(lower=1)
    df["Label"] = labels

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/demo_vitals.csv", index=False)

    X = df[cols]
    y = df["Label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=250, random_state=42, class_weight="balanced", max_depth=8
    )
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    print("Demo model accuracy:", round(accuracy_score(y_test, pred), 3))
    print(classification_report(y_test, pred))

    os.makedirs("model", exist_ok=True)
    dump({"model": model, "features": cols}, "model/vital_model.pkl")

if __name__ == "__main__":
    train_and_save_model()

