import pandas as pd
import joblib
from pathlib import Path

model = joblib.load(Path(__file__).resolve().parents[1] / "models/fraud_detection_model.pkl")

def predict_job(title, company_profile, description, requirements,
                benefits, salary_range, employment_type,
                telecommuting, has_company_logo, has_questions):

    data = pd.DataFrame([{
        'combined_text': ' '.join([title, company_profile, description, requirements, benefits]),
        'telecommuting': telecommuting,
        'has_company_logo': has_company_logo,
        'has_questions': has_questions,
        'description_length': len(description),
        'missing_profile': int(company_profile == ''),
        'missing_salary': int(salary_range == ''),
        'employment_type': employment_type
    }])

    return int(model.predict(data)[0])
