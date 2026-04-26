import pandas as pd
from sklearn.linear_model import LogisticRegression
from utils import extract_features

def take_action(prediction):
    if prediction == "High":
        print("ACTION: Immediate sales follow-up")
    elif prediction == "Medium":
        print("ACTION: Add to nurture campaign")
    else:
        print("ACTION: Mark as spam")

# Load dataset
df = pd.read_csv("data.csv")

# Convert messages → features
X = df["message"].apply(extract_features).apply(pd.Series)
y = df["label"]

# Train model
model = LogisticRegression()
model.fit(X, y)

print("✅ Model trained successfully\n")

# Test leads
test_leads = [
    "I want pricing urgently",
    "Just checking your product",
    "Earn money fast!!! click here"
]

for msg in test_leads:
    features = extract_features(msg)
    input_df = pd.DataFrame([features])

    prediction = model.predict(input_df)[0]

    print("="*40)
    print(f"Message: {msg}")
    print(f"Prediction: {prediction}")
    print(f"Features: {features}")

    take_action(prediction)

