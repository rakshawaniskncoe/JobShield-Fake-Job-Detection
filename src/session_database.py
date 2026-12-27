import streamlit as st
import pandas as pd
from datetime import datetime


def save_prediction(title, employment_type, prediction, red_flags):
    if "history" not in st.session_state:
        st.session_state.history = []

    st.session_state.history.append({
        "job_title": title,
        "employment_type": employment_type,
        "prediction": prediction,
        "red_flags": red_flags,
        "analyzed_at": datetime.now()
    })


def get_history():
    return pd.DataFrame(
        st.session_state.get("history", [])[::-1]
    )