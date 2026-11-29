
import pandas as pd
import re
from pathlib import Path

# 1. Locate dataset files
BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"

fake_path = DATASET_DIR / "Fake.csv"
true_path = DATASET_DIR / "True.csv"

# 2. Load datasets
fake_df = pd.read_csv(fake_path)
true_df = pd.read_csv(true_path)

print("\n========== DATASET INSPECTION ==========")

print("\nFake News Shape:", fake_df.shape)
print("Real News Shape:", true_df.shape)

print("\nFake News Columns:")
print(fake_df.columns.tolist())

print("\nReal News Columns:")
print(true_df.columns.tolist())

print("\nFirst 5 Fake News Records:")
print(fake_df.head())

print("\nFirst 5 Real News Records:")
print(true_df.head())

# 3. Check missing values
print("\nMissing Values in Fake Dataset:")
print(fake_df.isnull().sum())

print("\nMissing Values in Real Dataset:")
print(true_df.isnull().sum())

# 4. Add labels
# 0 = Fake News, 1 = Real News
fake_df["label"] = 0
true_df["label"] = 1

# 5. Combine datasets
df = pd.concat([fake_df, true_df], ignore_index=True)

print("\nCombined Dataset Shape:", df.shape)

# 6. Remove rows with missing title or text
df = df.dropna(subset=["title", "text"])

# 7. Remove duplicate news articles
df = df.drop_duplicates(subset=["title", "text"])

# 8. Combine title and article text
df["content"] = df["title"].astype(str) + " " + df["text"].astype(str)

# 9. Clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["content"] = df["content"].apply(clean_text)

# 10. Remove empty articles
df = df[df["content"].str.len() > 0]

# 11. Shuffle dataset
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# 12. Display final dataset information
print("\n========== CLEANED DATASET ==========")

print("Final Shape:", df.shape)

print("\nLabel Distribution:")
print(df["label"].value_counts())

print("\nSample Cleaned Articles:")
print(df[["content", "label"]].head(3))

# 13. Save cleaned dataset
output_path = DATASET_DIR / "processed_news.csv"
df[["content", "label"]].to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", output_path)
''