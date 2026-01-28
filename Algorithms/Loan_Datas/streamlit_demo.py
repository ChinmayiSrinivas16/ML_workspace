import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Loan Prediction App", page_icon="🏦", layout="wide")
st.title("🏦 Loan Prediction Dashboard")

with st.form("loan_form"):
    col1, col2 = st.columns(2)

    with col1:
        applicant_income = st.number_input("Applicant Income", min_value=0)
        coapplicant_income = st.number_input("Coapplicant Income", min_value=0)
        loan_amount = st.number_input("Loan Amount", min_value=0)
        loan_term = st.selectbox("Loan Term (months)", [180, 240, 360])

    with col2:
        credit_history = st.selectbox("Credit History", [0.0, 1.0])
        married = st.selectbox("Married", ["Yes", "No"])
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

    submitted = st.form_submit_button("Predict")

if submitted:
    # Prepare JSON payload
    payload = {
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": credit_history,
        "Married": married,
        "Self_Employed": self_employed,
        "Education": education,
        "Property_Area": property_area
    }

    # Call FastAPI backend
    response = requests.post("http://127.0.0.1:8000/predict", json=payload)

    if response.status_code == 200:
        result = response.json()["predicted_output"]
        if result == 1:
            st.success("✅ Loan Approved!")
            st.balloons()
        else:
            st.error("❌ Loan Not Approved.")
            st.snow()

        # Show bar chart of inputs
        st.subheader("📊 Input Data Visualization")
        numeric_data = pd.DataFrame([payload])[["ApplicantIncome", "CoapplicantIncome", "LoanAmount"]]
        st.bar_chart(numeric_data.T)
    else:
        st.error("Error calling API")
