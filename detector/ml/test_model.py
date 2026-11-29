
import joblib
from pathlib import Path

# Load saved model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "fake_news_pipeline.joblib"

model = joblib.load(MODEL_PATH)

# Test news articles
test_news = [
    "The government announced a new education policy today.",
    "SHOCKING! Scientists confirm that drinking petrol cures every disease!"
]

# Make predictions
predictions = model.predict(test_news)
probabilities = model.predict_proba(test_news)

for i, news in enumerate(test_news):
    result = "Real News" if predictions[i] == 1 else "Fake News"
    confidence = max(probabilities[i]) * 100

    print("\nNews:", news)
    print("Prediction:", result)
    print(f"Model confidence: {confidence:.2f}%")
