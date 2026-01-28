import streamlit as st
import pandas as pd
import joblib
import altair as alt
import sqlite3

# ---------------- Load Model ----------------
model = joblib.load("model_pipeline.pkl")  # replace with your model path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="🏦 Colorful Loan Prediction Dashboard",
    page_icon="💰",
    layout="wide"
)

# ---------------- BACKGROUND & STYLES ----------------
st.markdown(
    """
<style>
    [data-testid="stAppViewContainer"] {
        background-image: url("https://images.unsplash.com/photo-1565372918675-7e0c1f0f5f3c");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    [data-testid="stHeader"] {
        background: rgba(0,0,0,0);
    }
    [data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.8);
        border-radius: 10px;
    }
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        font-size: 16px;
        border-radius: 10px;
        padding: 10px;
    }
</style>
    """,
    unsafe_allow_html=True
)

# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect("loan_data.db")
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS loan_applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ApplicantIncome REAL,
    CoapplicantIncome REAL,
    LoanAmount REAL,
    Loan_Amount_Term INTEGER,
    Credit_History REAL,
    Married TEXT,
    Self_Employed TEXT,
    Education TEXT,
    Property_Area TEXT,
    Prediction TEXT,
    Probability REAL,
    Submission_Time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()
conn.close()

# ---------------- TITLE ----------------
st.markdown("<h1 style='text-align:center; color:#ff6f61;'>🏦 Loan Prediction Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#ffffff; font-size:18px;'>Enter applicant details to check loan eligibility and visualize insights.</p>", unsafe_allow_html=True)
st.markdown("---")

# ---------------- FORM ----------------
with st.form("loan_form"):
    st.subheader("💰 Financial Details")
    col1, col2 = st.columns(2)

    with col1:
        applicant_income = st.number_input("Applicant Income", min_value=0, step=1000)
        coapplicant_income = st.number_input("Coapplicant Income", min_value=0, step=1000)
        loan_amount = st.number_input("Loan Amount", min_value=0, step=1000)
        loan_term = st.selectbox("Loan Term (months)", [180, 240, 360])

    with col2:
        credit_history = st.selectbox("Credit History", [0.0, 1.0])
        married = st.selectbox("Married", ["Yes", "No"])
        self_employed = st.selectbox("Self Employed", ["Yes", "No"])
        education = st.selectbox("Education", ["Graduate", "Not Graduate"])
        property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

    submitted = st.form_submit_button("Predict 💵")

# ---------------- PREDICTION & DB INSERT ----------------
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

    try:
        prediction = model.predict(df)
        probability = model.predict_proba(df)[0][1]  # Probability of approval
        result = "Approved" if prediction[0] == 1 else "Rejected"

        # ---------- PREDICTION BOX ----------
        if prediction[0] == 1:
            st.success(f"✅ Loan Approved 🎉 (Probability: {probability*100:.2f}%)")
            st.balloons()
        else:
            st.error(f"❌ Loan Not Approved ❗ (Probability: {probability*100:.2f}%)")
            st.snow()

        # ---------- STORE IN DATABASE ----------
        conn = sqlite3.connect("loan_data.db")
        c = conn.cursor()
        c.execute("""
            INSERT INTO loan_applications (
                ApplicantIncome, CoapplicantIncome, LoanAmount, Loan_Amount_Term,
                Credit_History, Married, Self_Employed, Education, Property_Area,
                Prediction, Probability
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            applicant_income, coapplicant_income, loan_amount, loan_term,
            credit_history, married, self_employed, education, property_area,
            result, probability
        ))
        conn.commit()
        conn.close()

        st.info("💾 Submission saved to database successfully!")

        # ---------- BAR CHART ----------
        st.subheader("📊 Applicant Income vs Loan Amount")
        st.bar_chart(df[["ApplicantIncome", "LoanAmount"]].T)

    except Exception as e:
        st.error(f"⚠️ Error in prediction: {e}")

# ---------------- VIEW DATABASE SUBMISSIONS ----------------
if st.checkbox("Show all submissions"):
    conn = sqlite3.connect("loan_data.db")
    df_db = pd.read_sql_query("SELECT * FROM loan_applications", conn)
    conn.close()

    st.subheader("📋 All Loan Submissions")
    st.dataframe(df_db)

    # ---------- GRAPH 1: Prediction Counts ----------
    st.subheader("📊 Loan Prediction Results")
    pred_counts = df_db["Prediction"].value_counts()
    st.bar_chart(pred_counts)

    # ---------- GRAPH 2: Probability Distribution ----------
    st.subheader("📈 Probability of Approval Distribution")
    st.line_chart(df_db["Probability"])

    # ---------- GRAPH 3: Income vs Loan Amount Scatter ----------
    st.subheader("💰 Applicant Income vs Loan Amount (Colored by Prediction)")
    chart = alt.Chart(df_db).mark_circle(size=100).encode(
        x="ApplicantIncome",
        y="LoanAmount",
        color="Prediction",
        tooltip=["ApplicantIncome", "LoanAmount", "Prediction", "Probability"]
    ).interactive()
    st.altair_chart(chart, use_container_width=True)
