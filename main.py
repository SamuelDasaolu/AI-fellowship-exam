import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import os

# 2. Load model.pkl and scaler.pkl
model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')
print("Model and scaler loaded successfully.")


# 3. Define the input data model using Pydantic
class WineFeatures(BaseModel):
    fixed_acidity: float
    volatile_acidity: float
    citric_acid: float
    residual_sugar: float
    chlorides: float
    free_sulfur_dioxide: float
    total_sulfur_dioxide: float
    density: float
    pH: float
    sulphates: float
    alcohol: float

    # Swagger Documentation for easy testing at /docs
    class Config:
        json_schema_extra = {
            "example": {
                "fixed_acidity": 7.0,
                "volatile_acidity": 0.27,
                "citric_acid": 0.36,
                "residual_sugar": 20.7,
                "chlorides": 0.045,
                "free_sulfur_dioxide": 45.0,
                "total_sulfur_dioxide": 170.0,
                "density": 1.001,
                "pH": 3.0,
                "sulphates": 0.45,
                "alcohol": 8.8
            }
        }


app = FastAPI(title="Wine Quality Predictor API",
              description="An API to predict Wine quality (Average, Good, Bad, Best) based on chemical features.",
              version="1.0")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Wine Quality Prediction API. Go to /docs for details."}


# 4. Define the prediction endpoint
@app.post("/predict")
def predict_quality(features: WineFeatures):
    if model is None or scaler is None:
        return {"error": "Model or scaler not loaded. Ensure .joblib files are in the same directory."}

    try:
        input_data = np.array([[
            features.fixed_acidity,
            features.volatile_acidity,
            features.citric_acid,
            features.residual_sugar,
            features.chlorides,
            features.free_sulfur_dioxide,
            features.total_sulfur_dioxide,
            features.density,
            features.pH,
            features.sulphates,
            features.alcohol
        ]])
        # Apply Scaling Transformation
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)

        prediction_label = prediction[0]

        return {"prediction": prediction_label}

    except Exception as e: # Error Handling
        return {"error": f"Error during prediction: {str(e)}"}


# 6. Run the API server
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
