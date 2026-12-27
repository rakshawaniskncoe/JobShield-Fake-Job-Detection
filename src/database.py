import mysql.connector
import streamlit as st
import pandas as pd

def get_connection():
    return mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        port=st.secrets["mysql"]["port"],
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"]
    )
    
def save_prediction(title, employment_type, prediction, red_flags):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions
        (job_title, employment_type, prediction, red_flags)
        VALUES (%s, %s, %s, %s)
    """, (title, employment_type, prediction, red_flags))

    conn.commit()
    cursor.close()
    conn.close()

def get_history():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM predictions ORDER BY analyzed_at DESC")
    df = pd.DataFrame(cursor.fetchall())
    cursor.close()
    conn.close()
    return df