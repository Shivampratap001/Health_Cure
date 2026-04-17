"""
Retrain the maternal health risk prediction model with current scikit-learn version
"""
import pandas as pd
import joblib
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

print("Loading dataset...")
df = pd.read_csv('maternal_health_risk_dataset.csv')

print(f"Dataset shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Assuming the last column is the target (RiskLevel)
X = df.iloc[:, :-1]
y = df.iloc[:, -1]

print(f"\nFeature columns: {X.columns.tolist()}")
print(f"Target: {y.name}")
print(f"Target value counts:\n{y.value_counts()}")

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set size: {X_train.shape[0]}")
print(f"Test set size: {X_test.shape[0]}")

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train Gradient Boosting Classifier 
print("\nTraining Gradient Boosting Classifier...")
model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=5,
    random_state=42,
    verbose=1
)

model.fit(X_train_scaled, y_train)

# Evaluate
train_score = model.score(X_train_scaled, y_train)
test_score = model.score(X_test_scaled, y_test)

print(f"\nTraining accuracy: {train_score:.4f}")
print(f"Testing accuracy: {test_score:.4f}")

# Save the model
print("\nSaving model...")
joblib.dump(model, 'model/finalized_maternal_model.sav')
print("✓ Model saved to model/finalized_maternal_model.sav")

# Save the scaler (important for preprocessing input data)
joblib.dump(scaler, 'model/scaler.sav')
print("✓ Scaler saved to model/scaler.sav")

print("\n✓ Retraining complete!")
