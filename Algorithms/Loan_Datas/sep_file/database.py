import sqlite3
import pandas as pd
 
DB_NAME = "loan_data.db"
 
def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
 
    cursor.execute("""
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
 
def insert_record(data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
 
    cursor.execute("""
    INSERT INTO loan_applications (
        ApplicantIncome, CoapplicantIncome, LoanAmount, Loan_Amount_Term,
        Credit_History, Married, Self_Employed, Education, Property_Area,
        Prediction, Probability
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
 
    conn.commit()
    conn.close()
 
def fetch_summary():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("""
        SELECT Prediction, COUNT(*) AS Count
        FROM loan_applications
        GROUP BY Prediction
    """, conn)
    conn.close()
    return df
 
def fetch_all():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql("SELECT * FROM loan_applications", conn)
    conn.close()
    return df