
# Assignment: Build Your First Dataset

import pandas as pd

# -----------------------------
# Create Dataset
# -----------------------------
data = {
    "Student": ["Zoro", "Luffy", "Nami", "Robin", "Sanji", "Zenitsu"],
    "Study_Hours": [2, 3, 4, 5, 6, 7],
    "Marks": [50, 55, 65, 75, 85, 90]
}

df = pd.DataFrame(data)

# -----------------------------
# Display Dataset
# -----------------------------
print("Dataset:\n")
print(df)

# -----------------------------
# Identify Features & Labels
# -----------------------------
features = df[["Study_Hours"]]   # Input
labels = df["Marks"]             # Output

print("\nFeatures (Input):")
print(features)

print("\nLabels (Output):")
print(labels)

# -----------------------------
# Predict Relationship
# -----------------------------
print("\nPrediction Insight:")
print("As study hours increase, marks also increase.")
print("This shows a positive relationship between study hours and marks.")
print("Students who study more tend to score higher marks.")