import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load the bipolar dataset
df = pd.read_csv("data/bipolar_data.csv")

# Features & target
X = df.drop("bipolar_risk", axis=1)
y = df["bipolar_risk"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)

# Save model
with open("model/bipolar_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Bipolar model trained and saved successfully as model/bipolar_model.pkl!")
