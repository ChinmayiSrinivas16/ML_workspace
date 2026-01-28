import streamlit as st
import pandas as pd
import altair as alt
from backend import predict_and_store
from database import fetch_summary, fetch_all
 
# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="🏦 Loan Prediction Dashboard",
    page_icon="💰",
    layout="wide"
)
 
# ---------------- STYLES ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1565372918675-7e0c1f0f5f3c");
    background-size: cover;
}
.stButton>button {
    background-color: #ff4b4b;
    color: white;
    border-radius: 10px;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)
 
# ---------------- TITLE ----------------
st.markdown("<h1 style='text-align:center;color:#ff6f61;'>🏦 Loan Prediction Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:white;'>Check loan eligibility & view analytics</p>", unsafe_allow_html=True)
st.markdown("---")
 
# ---------------- FORM ----------------
with st.form("loan_form"):
    col1, col2 = st.columns(2)
 
    with col1:
        applicant_income = st.number_input("Applicant Income", 0)
        coapplicant_income = st.number_input("Coapplicant Income", 0)
        loan_amount = st.number_input("Loan Amount", 0)
        loan_term = st.selectbox("Loan Term", [180, 240, 360])
 
    with col2:
        credit_history = st.selectbox("Credit History", [0.0, 1.0])
        married = st.selectbox("Married", ["Yes", "No"])
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
 
    submit = st.form_submit_button("Predict 💵")
 
# ---------------- PREDICTION ----------------
if submit:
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
 
    result, probability = predict_and_store(data)
 
    if result == "Approved":
        st.success(f"✅ Loan Approved ({probability*100:.2f}%)")
        st.balloons()
    else:
        st.warning(f"❌ Loan Rejected ({probability*100:.2f}%)")
 
    # ---------- BAR CHART ----------
    df = pd.DataFrame([data])
    st.subheader("📊 Income vs Loan Amount")
 
    bar = alt.Chart(df).mark_bar(color="#61dafb").encode(
        x="ApplicantIncome",
        y="LoanAmount",
        tooltip=["ApplicantIncome", "LoanAmount"]
    )
    st.altair_chart(bar, use_container_width=True)
 
# ---------------- PIE CHART ----------------
st.markdown("---")
st.subheader("📈 Loan Approval Summary")
 
summary_df = fetch_summary()
if not summary_df.empty:
    pie = alt.Chart(summary_df).mark_arc(innerRadius=50).encode(
        theta="Count",
        color=alt.Color(
            "Prediction",
            scale=alt.Scale(
                domain=["Approved", "Rejected"],
                range=["green", "red"]
            )
        ),
        tooltip=["Prediction", "Count"]
    )
    st.altair_chart(pie, use_container_width=True)
 
# ---------------- TABLE ----------------
if st.checkbox("📄 Show all submissions"):
    st.dataframe(fetch_all(), use_container_width=True)