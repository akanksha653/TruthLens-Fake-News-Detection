import joblib
import pandas as pd

from pathlib import Path

# Load trained model
model_path = Path(
    "detector/ml/model/fake_news_pipeline.joblib"
)

model = joblib.load(model_path)

print("\n========== MODEL INFORMATION ==========")
print("Model:", type(model))
print("Pipeline steps:", model.named_steps.keys())
print("Classes:", model.classes_)

# Inspect dataset labels
df = pd.read_csv(
    "detector/ml/dataset/processed_news.csv"
)

print("\n========== DATASET INFORMATION ==========")
print("Dataset shape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nLabel distribution:")
print(df["label"].value_counts())

# Test prediction
test_news = [
    "Scientists have announced a new medical research discovery."
]

prediction = model.predict(test_news)

print("\n========== TEST PREDICTION ==========")
print("Input:", test_news[0])
print("Prediction:", prediction)

if hasattr(model, "predict_proba"):
    print("Probabilities:", model.predict_proba(test_news))