from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class LoanApplicants(BaseModel):
    customer_id: int
    name: str
    age: int
    income: float
    credit_score: int

@app.post("/loan_eligibility")
def check_loan_eligibility(applicant: LoanApplicants):
    if applicant.age < 18 or applicant.age > 65:
        return {"eligible": False, "reason": "Applicant must be at least 18 years old and no more than 65 years old."}
    if applicant.income < 20000 or applicant.income > 100000:
        return {"eligible": False, "reason": "Income must be between $20,000 and $100,000."}
    if applicant.credit_score < 600:
        return {"eligible": False, "reason": "Credit score must be at least 600."}
    
    return {
        "eligible": True, 
        "message": "Applicant is eligible for a loan.",
        "applicant_details": {
            "customer_id": applicant.customer_id,
            "name": applicant.name,
            "age": applicant.age,
            "income": applicant.income,
            "credit_score": applicant.credit_score
        }
    }

@app.get("/loan_eligibility/{customer_id}")
def get_loan_eligibility(customer_id: int):
    # In a real application, you would retrieve the applicant's details from a database.
    # For this example, we'll just return a placeholder response.
    return {
        "customer_id": customer_id,
        "eligible": True,
        "message": "Applicant is eligible for a loan."
    }
