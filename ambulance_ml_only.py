import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

df = pd.read_csv("ambulance_response_data_noisy.csv")

X = df.drop(columns=["incident_id", "response_time_min"])
y = df["response_time_min"]

categorical_features = [
    "traffic_level",
    "weather",
    "time_of_day",
    "day_of_week"
]

numerical_features = [
    "distance_km",
    "ambulance_availability"
]

preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numerical_features)
    ]
)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

pipeline = Pipeline(steps=[
    ("preprocessing", preprocessor),
    ("model", LinearRegression())
])

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Linear Regression Results")
print("-------------------------")
print(f"MAE: {mae:.2f}")
print(f"R2 : {r2:.2f}")

joblib.dump(pipeline, "ambulance_linear_regression.pkl")
print("\nModel saved as ambulance_linear_regression.pkl")

def predict_response_time(input_data):
    input_df = pd.DataFrame([input_data])
    prediction = pipeline.predict(input_df)[0]
    response_time = round(float(prediction), 2)
    response_time = max(2, min(response_time, 60))
    return response_time

sample_input = {
    "distance_km": 5.8,
    "traffic_level": "High",
    "weather": "Rain",
    "time_of_day": "Evening",
    "day_of_week": "Fri",
    "ambulance_availability": 1
}

print("\nPredicted Response Time:",
      predict_response_time(sample_input), "minutes")
