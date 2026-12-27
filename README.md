# 🛡️ JobShield – Intelligent Job Fraud Detection System

An end-to-end machine learning application designed to identify potentially fraudulent job postings using Natural Language Processing, machine learning and rule-based risk detection.

## 🌐 Live Demo

[Launch JobShield](https://jobshield-fraud-detector.streamlit.app/)

The online application uses session-based prediction history, while the local application supports persistent MySQL storage.

## Overview

JobShield helps job seekers identify suspicious recruitment advertisements by analyzing job descriptions, company profiles, employment details and common fraud indicators.

The application combines machine learning predictions with rule-based warning signs to provide an informative job risk assessment.

## Key Features

- Real-time fake job detection
- NLP-based text analysis using TF-IDF
- Multiple machine learning model comparison
- Hyperparameter tuning using GridSearchCV
- Rule-based fraud risk indicators
- Interactive Streamlit web application
- MySQL database integration
- Prediction history and analytics dashboard
- Downloadable CSV reports

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python, SQL |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF |
| Web Application | Streamlit |
| Database | MySQL |
| Model Serialization | Joblib |
| Development Tools | VS Code, Jupyter Notebook |

## Dataset

The project uses the Employment Scam Aegean Dataset (EMSCAD), containing 17,880 job postings.

- Genuine postings: 17,014
- Fraudulent postings: 866

Dataset: [Real or Fake Job Posting Prediction](https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction)

## Machine Learning Workflow

1. Data understanding and preprocessing
2. Exploratory data analysis
3. Feature engineering
4. TF-IDF text vectorization
5. Handling class imbalance
6. Model training and comparison
7. Hyperparameter tuning
8. Model evaluation and serialization
9. Application integration

## Model Performance

| Model | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Logistic Regression | 50.3% | 86.9% | 63.7% |
| Linear SVM | 81.4% | 79.9% | 80.6% |
| Random Forest | 88.9% | 65.8% | 75.7% |

Linear SVM was selected based on its F1-score and balance between precision and recall.

- Best hyperparameter: C = 1
- GridSearchCV F1-score: 80.61%

## System Architecture

Job Posting Input → Feature Engineering → ML Prediction → Risk Detection → MySQL Storage → Analytics Dashboard

## Installation

1. Clone this repository.
2. Install the required dependencies using `pip install -r requirements.txt`.
3. Execute `schema.sql` in MySQL.
4. Create `.streamlit/secrets.toml` and configure your local MySQL password under the `[mysql]` section.
5. Run the application using `streamlit run src/main.py`.
## Application Screenshots

### Job Analysis Interface
![Home](screenshots/home.png)

### Fraudulent Job Detection
![Fraud Detection](screenshots/fraud_detection.png)

### Genuine Job Detection
![Genuine Detection](screenshots/genuine_detection.png)

### Analytics Dashboard
![Dashboard](screenshots/dashboard.png)

## Future Enhancements

- Multilingual job posting analysis
- Job URL-based analysis
- Explainable AI integration
- Company verification
- Cloud database integration

## Disclaimer

JobShield provides machine learning-based predictions and predefined risk indicators. Its results should not be considered definitive proof of job authenticity or fraud.

## Developer

**Raksha Madhusudan Wani**

B.E. Computer Engineering | Savitribai Phule Pune University

Interested in Machine Learning, Artificial Intelligence and Data Analytics.

[GitHub Profile](https://github.com/rakshawaniskncoe)