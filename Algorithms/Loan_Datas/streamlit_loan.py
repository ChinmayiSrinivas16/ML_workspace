# import streamlit as st
# import pandas as pd
# import joblib
# import altair as alt

# # Load your trained model pipeline
# model = joblib.load("model_pipeline.pkl")

# # Custom page config
# st.set_page_config(page_title="Loan Prediction App", page_icon="🏦", layout="wide")

# # Add custom background using CSS
# page_bg = """
# <style>
# [data-testid="stAppViewContainer"] {
#     background-image: url("https://images.unsplash.com/photo-1565372918675-7e0c1f0f5f3c");
#     background-size: cover;
# }
# [data-testid="stHeader"] {
#     background: rgba(0,0,0,0);
# }
# [data-testid="stSidebar"] {
#     background-color: #f0f2f6;
# }
# </style>
# """
# st.markdown(page_bg, unsafe_allow_html=True)

# # Title
# st.title("🏦 Loan Prediction Dashboard")

# st.write("Fill in the details below to check loan eligibility and view insights.")

# # Form layout
# with st.form("loan_form"):
#     col1, col2 = st.columns(2)

#     with col1:
#         applicant_income = st.number_input("Applicant Income", min_value=0)
#         coapplicant_income = st.number_input("Coapplicant Income", min_value=0)
#         loan_amount = st.number_input("Loan Amount", min_value=0)
#         loan_term = st.selectbox("Loan Term (months)", [180, 240, 360])

#     with col2:
#         credit_history = st.selectbox("Credit History", [0.0, 1.0])
#         married = st.selectbox("Married", ["Yes", "No"])
#         self_employed = st.selectbox("Self Employed", ["Yes", "No"])
#         education = st.selectbox("Education", ["Graduate", "Not Graduate"])
#         property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

#     submitted = st.form_submit_button("Predict")

# # Run prediction when form is submitted
# if submitted:
#     data = {
#         "ApplicantIncome": applicant_income,
#         "CoapplicantIncome": coapplicant_income,
#         "LoanAmount": loan_amount,
#         "Loan_Amount_Term": loan_term,
#         "Credit_History": credit_history,
#         "Married": married,
#         "Self_Employed": self_employed,
#         "Education": education,
#         "Property_Area": property_area
#     }
#     df = pd.DataFrame([data])

#     prediction = model.predict(df)

#     # Display result with celebration
#     if prediction[0] == 1:
#         st.success("✅ Loan Approved!")
#         st.balloons()
#     else:
#         st.error("❌ Loan Not Approved.")
#         st.snow()

#     # Show graph of income vs loan amount
#     chart = alt.Chart(df).mark_bar(color="steelblue").encode(
#         x="ApplicantIncome",
#         y="LoanAmount",
#         tooltip=["ApplicantIncome", "LoanAmount"]
#     ).properties(
#         width=600,
#         height=400,
#         title="Applicant Income vs Loan Amount"
#     )
#     st.altair_chart(chart, use_container_width=True)

import streamlit as st
import pandas as pd
import joblib

# Load your trained model pipeline
model = joblib.load("model_pipeline.pkl")

# Page config
st.set_page_config(page_title="Loan Prediction App", page_icon="🏦", layout="wide")

# Custom background using CSS
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1521791136064-1d8c49d0e8d4");
    background-size: cover;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}
[data-testid="stSidebar"] {
    background-color: #f0f2f6;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# Title
st.title("🏦 Loan Prediction Dashboard")

st.write("Fill in the details below to check loan eligibility.")

# Form layout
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

# Run prediction when form is submitted
if submitted:
    data = {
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
    df = pd.DataFrame([data])

    prediction = model.predict(df)

    # Display result with celebration
    if prediction[0] == 1:
        st.success("✅ Loan Approved!")
        st.balloons()
    else:
        st.error("❌ Loan Not Approved.")
        st.snow()

    # Display a simple bar chart of numeric inputs
    st.subheader("📊 Input Data Visualization")
    numeric_data = df[["ApplicantIncome", "CoapplicantIncome", "LoanAmount"]]
    st.bar_chart(numeric_data.T)  # transpose so each feature is a bar
