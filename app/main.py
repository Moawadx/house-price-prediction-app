import os
import json
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

# 1. Initialize FastAPI App
app = FastAPI(
    title="House Price Prediction API",
    description="API for predicting house prices based on modern machine learning pipelines.",
    version="1.0.0"
)

# Enable CORS for Frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Paths to Artifacts
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "../models/house_price.pkl")
LOCATIONS_PATH = os.path.join(BASE_DIR, "../models/locations.json")

# Fallback to local paths if running directly inside folders
if not os.path.exists(MODEL_PATH):
    MODEL_PATH = "house_price.pkl"
if not os.path.exists(LOCATIONS_PATH):
    LOCATIONS_PATH = "locations.json"

# 3. Load Model and Locations on Startup
model = None
allowed_locations = []

try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print("Model loaded successfully!")
    if os.path.exists(LOCATIONS_PATH):
        with open(LOCATIONS_PATH, "r") as f:
            allowed_locations = json.load(f)
        print("Locations loaded successfully!")
except Exception as e:
    print(f"Error loading artifacts: {e}")

# 4. Input Data Schema (Validation)
class HouseInput(BaseModel):
    carpet_area_sqft: float = Field(..., gt=0, description="Carpet area in square feet")
    floor_num: int = Field(..., ge=-1, description="Floor number (-1 for basement, 0 for ground)")
    bathroom: int = Field(..., ge=0, description="Number of bathrooms")
    balcony: int = Field(..., ge=0, description="Number of balconies")
    location_grouped: str = Field(..., description="Location of the property")
    Furnishing: str = Field("Unknown", description="Furnishing status")
    Transaction: str = Field("Unknown", description="Transaction type")
    Ownership: str = Field("Unknown", description="Ownership type")
    facing: str = Field("Unknown", description="Facing direction")

# 5. Endpoints
@app.get("/")
def read_root():
    return {"message": "House Price Prediction API is up and running!"}

@app.get("/locations")
def get_locations():
    """Returns the list of allowed locations for the dropdown."""
    return {"locations": allowed_locations}

@app.post("/predict")
def predict_price(data: HouseInput):
    """Predicts the price of a house given its features."""
    if model is None:
        raise HTTPException(status_code=500, detail="Model is not loaded on server.")
    
    try:
        # Convert Pydantic input to Pandas DataFrame matching model features
        input_dict = data.dict()
        input_df = pd.DataFrame([input_dict])
        
        # Predict (Log Transformed Price)
        pred_log = model.predict(input_df)[0]
        
        # Invert Log Transformation to get actual price in Rupees
        predicted_price = float(np.expm1(pred_log))
        
        return {
            "predicted_price_rupees": round(predicted_price, 2),
            "formatted_price": f"{predicted_price:,.2f} INR"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Prediction error: {str(e)}")