# 🏠 House Price Prediction API

A production-ready **Machine Learning API** built using **FastAPI** and **Scikit-Learn** that predicts California house prices from housing features. The API supports both **single predictions via JSON** and **batch predictions via CSV uploads**.

---

## 🚀 Features

* ✅ Predict house prices using a trained Machine Learning model.
* ✅ Single prediction endpoint using JSON input.
* ✅ Batch prediction endpoint using CSV uploads.
* ✅ Input validation with Pydantic.
* ✅ Health check endpoint.
* ✅ Download predictions as a CSV file.
* ✅ Interactive API documentation using Swagger UI.

---

## 🛠️ Tech Stack

* **Python 3.12**
* **FastAPI**
* **Scikit-Learn**
* **Pandas**
* **Pydantic**
* **Joblib**
* **Uvicorn**

---

## 📂 Project Structure

```text
house_price_prediction/
│
├── main.py                     # FastAPI application
├── train.py                    # Model training script
├── explore.py                  # Data exploration notebook/script
├── house_price_model.joblib    # Trained Random Forest model
├── house_columns.joblib        # Feature column names
├── requirements.txt
├── pyproject.toml
├── README.md
└── .gitignore
```

---

## 📊 Model Information

**Algorithm:** Random Forest Regressor

**Dataset:** California Housing Dataset

### Input Features

| Feature    | Description                    |
| ---------- | ------------------------------ |
| MedInc     | Median income in block group   |
| HouseAge   | Median house age               |
| AveRooms   | Average rooms per household    |
| AveBedrms  | Average bedrooms per household |
| Population | Population of block group      |
| AveOccup   | Average household occupancy    |
| Latitude   | Geographic latitude            |
| Longitude  | Geographic longitude           |

### Model Performance

* **R² Score:** 0.80
* **Mean Squared Error:** $25,602

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/Ankit-rana18/house-price-prediction-api.git
cd house-price-prediction-api
```

---

## Create Virtual Environment

### Using UV

```bash
uv venv
```

Activate:

#### Windows

```bash
.venv\Scripts\Activate.ps1
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

---

## Install Dependencies

### Using UV

```bash
uv sync
```

or

```bash
uv pip install -r requirements.txt
```

---

# ▶️ Running the Application

```bash
uv run uvicorn main:app --reload
```

or

```bash
uvicorn main:app --reload
```

Server runs at:

```text
http://127.0.0.1:8000
```

---

# 📖 API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

# 🔥 API Endpoints

---

## Home Endpoint

### Request

```http
GET /
```

### Response

```json
{
  "message": "Welcome to the House Price Prediction API!"
}
```

---

## Health Check

### Request

```http
GET /health
```

### Response

```json
{
  "status": "healthy",
  "model": "RandomForestRegressor",
  "features": [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude"
  ],
  "error": "Mean Squared Error: $25602, R-squared: 0.8"
}
```

---

# 🏠 Single Prediction

### Endpoint

```http
POST /predict
```

### Request Body

```json
{
  "MedInc": 8.3252,
  "HouseAge": 41,
  "AveRooms": 6.984,
  "AveBedrms": 1.024,
  "Population": 322,
  "AveOccup": 2.555,
  "Latitude": 37.88,
  "Longitude": -122.23
}
```

### Response

```json
{
  "predicted_price": "$452321.24",
  "confidence_range": [
    "$426719.24",
    "$477923.24"
  ]
}
```

---

# 📁 Batch Prediction Using CSV

### Endpoint

```http
POST /predict_csv
```

Upload a CSV file with the following columns:

```text
MedInc,
HouseAge,
AveRooms,
AveBedrms,
Population,
AveOccup,
Latitude,
Longitude
```

### Example CSV

```csv
MedInc,HouseAge,AveRooms,AveBedrms,Population,AveOccup,Latitude,Longitude
8.32,41,6.98,1.02,322,2.55,37.88,-122.23
5.63,20,5.81,1.10,400,3.10,34.20,-118.40
```

The API returns a downloadable CSV containing the original data plus:

```text
predicted_price
```

---

# 🧪 Testing with cURL

### Single Prediction

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
-H "Content-Type: application/json" \
-d '{
"MedInc":8.3252,
"HouseAge":41,
"AveRooms":6.984,
"AveBedrms":1.024,
"Population":322,
"AveOccup":2.555,
"Latitude":37.88,
"Longitude":-122.23
}'
```

---

# Future Improvements

* Docker deployment
* CI/CD pipeline
* Model versioning
* Cloud deployment on AWS/Azure
* Authentication and rate limiting
* Model monitoring and logging

---

# 👨‍💻 Author

**Ankit Rana**

* MSc Data Science, VIT Vellore
* Data Engineer | AI Engineer | GenAI Developer

GitHub:
https://github.com/Ankit-rana18

LinkedIn:
https://www.linkedin.com/in/ankit-rana-1aa386253/

---

⭐ If you found this project useful, please consider giving it a star.
