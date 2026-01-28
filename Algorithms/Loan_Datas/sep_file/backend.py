import joblib
import pandas as pd
from database import insert_record, create_table
 
# Load model
model = joblib.load("model_pipeline.pkl")
 
# Ensure DB table exists
create_table()
 
def predict_and_store(data):
    df = pd.DataFrame([data])
 
    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]
 
    result = "Approved" if prediction == 1 else "Rejected"
 
    insert_record((
        data["ApplicantIncome"],
        data["CoapplicantIncome"],
        data["LoanAmount"],
        data["Loan_Amount_Term"],
        data["Credit_History"],
        data["Married"],
        data["Self_Employed"],
        data["Education"],
        data["Property_Area"],
        result,
        probability
    ))
 
    return result, probability