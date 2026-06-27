from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import json

app = FastAPI()

with open('customer_profiles.json', 'r') as f:
    data = json.load(f)

@app.get("/customer")
def get_customer_profiles():
    return data


@app.get("/customer/{customer_id}")
def get_customer_profile(customer_id: int):
    for customer in data.values():
        if customer["customer_id"] == customer_id:
            return customer
    raise HTTPException(status_code=404, detail="Customer with ID {} not found".format(customer_id)``)

