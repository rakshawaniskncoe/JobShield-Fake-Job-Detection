import streamlit as st
from predict import predict_job
from risk_indicators import detect_risks
import os

if os.getenv("JOBSHIELD_STORAGE") == "mysql":
    from database import save_prediction, get_history
else:
    from session_database import save_prediction, get_history

st.set_page_config(
    page_title="JobShield | Fake Job Detector",
    page_icon="🛡️",
    layout="wide"
)

with st.sidebar:
    st.title("🛡️ JobShield")
    st.caption("Storage: " + os.getenv("JOBSHIELD_STORAGE", "session"))
    page = st.radio("Navigation", ["Job Analysis", "Analytics Dashboard"])
    st.markdown("### About")
    st.write("An ML-powered system designed to identify potentially fraudulent job postings.")

    st.divider()
    st.markdown("### Model Performance")
    st.metric("Cross-validation F1-score", "80.61%")
    st.write("Algorithm: Linear SVM")

    st.divider()
    st.markdown("### Safety Tips")
    st.write("• Never pay recruitment fees.")
    st.write("• Verify the company's official website.")
    st.write("• Avoid sharing sensitive information.")

    st.divider()
    st.caption("Developed by Raksha Wani")


if page == "Job Analysis":
    st.title("🛡️ JobShield")
    st.subheader("Intelligent Job Fraud Detection System")
    st.write("Analyze job postings and identify potential recruitment scams.")
    st.divider()
    st.subheader("📋 Enter Job Posting Details")

    col1, col2 = st.columns(2)

    with col1:
        title = st.text_input("Job Title")
        company_profile = st.text_area("Company Profile")
        description = st.text_area("Job Description", height=180)

    with col2:
        salary_range = st.text_input("Salary Range")
        requirements = st.text_area("Job Requirements")
        benefits = st.text_area("Job Benefits", height=180)

    employment_type = st.selectbox("Employment Type", [
        "Full-time", "Part-time", "Contract",
        "Temporary", "Other", "Not specified"
    ])

    telecommuting = st.checkbox("Remote Job")
    has_company_logo = st.checkbox("Company Logo Available")
    has_questions = st.checkbox("Screening Questions Available")

    if st.button("Analyze Job", type="primary"):
        if not title.strip() or not description.strip():
            st.warning("Please enter the job title and description.")
        else:
            prediction = predict_job(
                title, company_profile, description, requirements,
                benefits, salary_range, employment_type,
                int(telecommuting), int(has_company_logo), int(has_questions)
            )

            if prediction == 1:
                st.error("⚠️ Potentially Fraudulent Job")
            else:
                st.success("✅ Likely Genuine Job")

            st.caption("This prediction is not a guarantee of job authenticity.")

            text = " ".join([title, company_profile, description, requirements, benefits])
            risks = detect_risks(text, company_profile, has_company_logo)

            st.subheader("🚩 Fraud Risk Indicators")

            if risks:
                for risk in risks:
                    st.warning(risk)
            else:
                st.info("No predefined warning signs detected.")

            st.metric("Red Flags Detected", len(risks))
            save_prediction(title, employment_type, prediction, len(risks))
            st.success("Prediction saved to history!")
            st.caption("Warning signs are not definitive proof of fraud.")


elif page == "Analytics Dashboard":
    st.title("📊 Analytics Dashboard")
    df = get_history()

    if df.empty:
        st.info("No predictions recorded yet.")
    else:
        total = len(df)
        genuine = (df["prediction"] == 0).sum()
        fraud = (df["prediction"] == 1).sum()

        c1, c2, c3 = st.columns(3)

        c1.metric("Total Jobs Analyzed", total)
        c2.metric("Likely Genuine Jobs", genuine)
        c3.metric("Potentially Fraudulent Jobs", fraud)

        st.divider()
        st.subheader("Prediction Distribution")

        counts = df["prediction"].map({
            0: "Likely Genuine",
            1: "Potential Fraud"
        }).value_counts()

        st.bar_chart(counts)
        fraud_rate = (fraud / total) * 100
        st.metric("Potential Fraud Rate", f"{fraud_rate:.2f}%")
        st.progress(float(fraud_rate / 100))

        st.divider()
        st.subheader("📋 Prediction History")

        history = df.copy()
        history["prediction"] = history["prediction"].map({
            0: "Likely Genuine",
            1: "Potential Fraud"
        })

        st.dataframe(history, hide_index=True)

        st.download_button(
            "Download CSV Report",
            history.to_csv(index=False),
            file_name="jobshield_report.csv",
            mime="text/csv"
        )