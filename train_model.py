import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# 1. Load the dataset
print("Loading data...")
df = pd.read_csv("Crop_recommendation.csv")

# 2. Separate features (Inputs) and target (Output)
# Features: N, P, K, temperature, humidity, ph, rainfall
X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
y = df['label'] # The crop name

# 3. Split data into Training set (80%) and Testing set (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Initialize and Train the Machine Learning Model
print("Training the Random Forest model (this might take a few seconds)...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Check accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(print(f"Model Training Complete! Accuracy: {accuracy * 100:.2f}%"))

# 6. Save the trained model to a file so we can use it in our web app later
joblib.dump(model, "crop_model.pkl")
print("Model saved successfully as 'crop_model.pkl'!")