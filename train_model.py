import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix
)

print("Loading dataset...")

# Load dataset
data = pd.read_csv("lung_cancer_cleaned.csv")

print("Original dataset:", data.shape)

# Remove duplicate records
data = data.drop_duplicates().copy()

print("After removing duplicates:", data.shape)

# Separate features and target
X = data.drop("LUNG_CANCER", axis=1)

y = data["LUNG_CANCER"].str.strip().str.upper()

# Identify column types
categorical_columns = X.select_dtypes(
    include=["object"]
).columns.tolist()

numerical_columns = X.select_dtypes(
    include=["number"]
).columns.tolist()

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns
        ),
        (
            "numerical",
            "passthrough",
            numerical_columns
        )
    ]
)

# Create model
model = Pipeline([
    ("preprocessor", preprocessor),

    ("classifier", RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        min_samples_leaf=2,
        n_jobs=-1
    ))
])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining model...")

# Train
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
print("\nMODEL EVALUATION")

print(
    "Accuracy:",
    accuracy_score(y_test, predictions)
)

print(
    "Balanced Accuracy:",
    balanced_accuracy_score(y_test, predictions)
)

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predictions,
        labels=["NO", "YES"],
        zero_division=0
    )
)

print("\nConfusion Matrix:")

print(
    confusion_matrix(
        y_test,
        predictions,
        labels=["NO", "YES"]
    )
)

# Save model
os.makedirs("models", exist_ok=True)

joblib.dump(
    model,
    "models/lung_cancer_model.pkl"
)

print("\nModel saved successfully!")

print("Location: models/lung_cancer_model.pkl")
