import joblib
import pandas as pd
from fastapi import FastAPI,HTTPException,UploadFile, File
from fastapi.responses import StreamingResponse  
from pydantic import BaseModel,Field
import io

app = FastAPI()

model = joblib.load('house_price_model.joblib')
feature_columns = joblib.load('house_columns.joblib')

class HouseFeatures(BaseModel):
    MedInc: float = Field(gt=0, description="Median income in block group")
    HouseAge: float = Field(gt=0, description="Median house age in block group")
    AveRooms: float = Field(gt=0, description="Average number of rooms per household")
    AveBedrms: float = Field(gt=0, description="Average number of bedrooms per household")
    Population: float = Field(gt=0, description="Block group population")
    AveOccup: float = Field(gt=0, description="Average number of household members")
    Latitude: float = Field(ge=32, le=42, description="Block group latitude")
    Longitude: float = Field(ge=-124, le=-114, description="Block group longitude")

@app.get("/")
def home():
    return {"message": "Welcome to the House Price Prediction API!",
            "usage": "Send a POST request to /predict with house features to get the predicted price."}

@app.get('/health')
def health_check():
    return {"status": "healthy",
            'model': 'RandomForestRegressor',
            'features': feature_columns.tolist(),
            'error': 'Mean Squared Error: $25602, R-squared: 0.8'}

@app.post("/predict")
def predict_price(features: HouseFeatures):
    try:
        input_data = pd.DataFrame([features.dict()])
        prediction = model.predict(input_data)
        return {"predicted_price": f"${prediction[0]*100000:.2f}",
                "confidence_range": [f"${prediction[0]*100000 - 25602:.2f}", f"${prediction[0]*100000 + 25602:.2f}"]}  # Scale the prediction to actual price
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/predict_csv")
async def predict_price_csv(file: UploadFile = File(...)):
    if file.content_type != 'text/csv':
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a CSV file.")
    content = await file.read()

    try:
        input_data = pd.read_csv(io.StringIO(content.decode('utf-8')))
        missing_cols = set(feature_columns) - set(input_data.columns)
        if missing_cols:
            raise HTTPException(status_code=400, detail=f"Missing columns in CSV: {missing_cols}")

        input_data = input_data[feature_columns]  # Ensure the order of columns matches the model's training
        predictions = model.predict(input_data)
        input_data['predicted_price'] = predictions * 100000  # Scale the prediction to actual price

        output = io.StringIO()
        input_data.to_csv(output, index=False)
        output.seek(0)

        return StreamingResponse(output, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=predictions.csv"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
