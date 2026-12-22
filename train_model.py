import pandas as pd, joblib
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "dataset" / "machine_data.csv")
X, y = df.drop(columns="breakdown"), df["breakdown"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = RandomForestClassifier(n_estimators=200, random_state=42).fit(Xtr, ytr)
pred = model.predict(Xte)
print("MODEL TRAINING COMPLETE\n")
print("Test accuracy:", round(accuracy_score(yte, pred), 3))
print("Classification report:\n", classification_report(yte, pred))
joblib.dump({"model": model, "features": list(X.columns)}, root / "model" / "machine_model.joblib")
print("Model saved: machine_model.joblib")
