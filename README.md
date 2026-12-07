# PRISM-Streamlit-App
# PRISM: Predictive Risk Intelligence for Suspicious Monitoring

PRISM is an academic data science project that groups fraud-monitoring alert records
by masked account and ranks the groups by risk using Isolation Forest, an unsupervised
anomaly detection algorithm. The results are presented through a Streamlit application.

> This is an independent academic project (BCA, Career Point University, Kota).
> It is not an official product of any bank and is not used by any bank.

## Features
- Six features per masked account group: alert_count, unique_scenarios,
  total_amount, avg_amount, max_severity, avg_severity
- StandardScaler followed by Isolation Forest (200 trees, random_state=42)
- Risk levels: High (15%), Medium (35%), Low (50%), based on relative ranking
- Account numbers are masked in all outputs

## Project Structure
PRISM_Streamlit_App/
- app.py
- requirements.txt
- model/ (scaler.pkl, isolation_forest.pkl)
- data/ (account_features.csv)

## Run Locally
pip install -r requirements.txt
streamlit run app.py

## Important Notes
- Transaction amounts are synthetic, not real.
- Severity scores were assigned manually using domain understanding.
- No confirmed fraud labels were available, so accuracy and precision were not measured.
- The original alert data and real account numbers are not included in this repository.

## Tech Stack
Python, pandas, NumPy, scikit-learn, Matplotlib, joblib, Streamlit

## Author
Riddhima Sharma (K25353), BCA 5th Semester
