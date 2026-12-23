import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Load the CSV file
df = pd.read_csv("marks.csv")

# Calculate mean and covariance
print("Mean:")
print(df[["Study_Hours", "Marks"]].mean())

print("\nCovariance matrix:")
print(df[["Study_Hours", "Marks"]].cov())

# Independent and dependent variables
X = df[["Study_Hours"]]
y = df["Marks"]

# Train the model
model = LinearRegression()
model.fit(X, y)

print("\nCoefficient (slope):", model.coef_[0])
print("Intercept:", model.intercept_)

# Predict marks for the students in the CSV file
y_pred = model.predict(X)
df["Predicted_Marks"] = y_pred

print("\nPredictions:")
print(df)

# Check model accuracy
print("\nR2 Score:", r2_score(y, y_pred))

# Predict marks for a student who studies for 7 hours
new_student = pd.DataFrame({"Study_Hours": [7]})
prediction = model.predict(new_student)

print("\nPredicted marks for 7 study hours:", prediction[0])
