"""
train.py -- Train the multi-label page suggestion ML model and save pickles.

Usage (from project root):
    python backend/ml/train.py

Output files (saved in backend/ml/):
    page_model.pkl    -- trained OneVsRest(LinearSVC) classifier
    vectorizer.pkl    -- fitted TfidfVectorizer
    mlb.pkl           -- fitted MultiLabelBinarizer
"""

import os
import pickle
import sys

# make sure dataset.py is importable
sys.path.insert(0, os.path.dirname(__file__))
from dataset import get_training_data

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.multiclass import OneVsRestClassifier
from sklearn.svm import LinearSVC
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, hamming_loss, accuracy_score

# 1. Load dataset
print("Loading dataset...")
data = get_training_data()
prompts = [item[0] for item in data]
labels  = [item[1] for item in data]
print(f"  Total samples: {len(prompts)}")

# 2. Encode labels
mlb = MultiLabelBinarizer()
Y = mlb.fit_transform(labels)
print(f"  Page classes ({len(mlb.classes_)}): {list(mlb.classes_)}")

# 3. Vectorize text
vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    max_features=8000,
    sublinear_tf=True,
    strip_accents='unicode',
    analyzer='word',
    token_pattern=r'\w{1,}',
    min_df=1,
)

# 4. Train / test split
X_train_raw, X_test_raw, Y_train, Y_test = train_test_split(
    prompts, Y, test_size=0.15, random_state=42
)

X_train = vectorizer.fit_transform(X_train_raw)
X_test  = vectorizer.transform(X_test_raw)

# 5. Train model
print("\nTraining OneVsRest(LinearSVC)...")
model = OneVsRestClassifier(LinearSVC(C=1.0, max_iter=2000), n_jobs=-1)
model.fit(X_train, Y_train)

# 6. Evaluate
Y_pred = model.predict(X_test)

hl = hamming_loss(Y_test, Y_pred)
subset_acc = accuracy_score(Y_test, Y_pred)

print("\n--- Evaluation Results ---")
print(f"  Hamming Loss (lower=better) : {hl:.4f}")
print(f"  Subset Accuracy             : {subset_acc:.4f}")
print("\n--- Per-label Classification Report ---")
print(classification_report(Y_test, Y_pred, target_names=mlb.classes_, zero_division=0))

# 7. Quick smoke test
SMOKE_TESTS = [
    "Build an e-commerce store with payment integration",
    "Personal portfolio for a graphic designer",
    "SaaS project management tool with team collaboration",
    "Restaurant booking and menu website",
    "Travel blog with gallery and itineraries",
    "Doctor appointment booking clinic website",
    "Online learning platform with courses and quizzes",
    "Community social network for professionals",
]

print("\n--- Smoke Tests ---")
for test_prompt in SMOKE_TESTS:
    vec   = vectorizer.transform([test_prompt])
    pred  = model.predict(vec)
    pages = mlb.inverse_transform(pred)[0]
    print(f"  Prompt : {test_prompt[:60]}")
    print(f"  Pages  : {sorted(pages)}\n")

# 8. Save model artifacts
out_dir = os.path.dirname(os.path.abspath(__file__))

model_path      = os.path.join(out_dir, "page_model.pkl")
vectorizer_path = os.path.join(out_dir, "vectorizer.pkl")
mlb_path        = os.path.join(out_dir, "mlb.pkl")

with open(model_path, "wb")      as f: pickle.dump(model, f)
with open(vectorizer_path, "wb") as f: pickle.dump(vectorizer, f)
with open(mlb_path, "wb")        as f: pickle.dump(mlb, f)

print("--- Model saved ---")
print(f"  {model_path}")
print(f"  {vectorizer_path}")
print(f"  {mlb_path}")
print("\nDone!")
