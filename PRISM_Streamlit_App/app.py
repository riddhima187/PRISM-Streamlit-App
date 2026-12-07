import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from utils import (
    load_account_features,
    load_saved_model,
    prepare_risk_levels
)

# Page setup
st.set_page_config(
    page_title="PRISM | Predictive Risk Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown(
    """
    <style>
        .main {
            background-color: #f4f6f8;
        }
        .stMetric {
            background-color: white;
            border-radius: 12px;
            padding: 15px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        }
        h1 {
            color: #1f4e79;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: white;
            border-radius: 8px;
            padding: 10px 20px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# Title
st.title("🛡️ PRISM")
st.caption(
    "Predictive Risk Intelligence for Suspicious Monitoring"
)

# Load data and model
df = load_account_features()
scaler, model = load_saved_model()
df = prepare_risk_levels(df)

# Sidebar
st.sidebar.title("🛡️ PRISM")
st.sidebar.caption(
    "Predictive Risk Intelligence for Suspicious Monitoring"
)

st.sidebar.divider()

risk_filter = st.sidebar.multiselect(
    "Select Risk Level",
    options=["High", "Medium", "Low"],
    default=["High", "Medium", "Low"]
)

min_alerts = st.sidebar.slider(
    "Minimum Alert Count",
    min_value=int(df["alert_count"].min()),
    max_value=int(df["alert_count"].max()),
    value=int(df["alert_count"].min())
)

st.sidebar.divider()
st.sidebar.info(
    "PRISM helps identify potentially suspicious accounts using "
    "anomaly detection and risk scoring."
)

# Apply filters
filtered_df = df[
    (df["Risk_Level"].isin(risk_filter)) &
    (df["alert_count"] >= min_alerts)
]

# KPI cards
st.subheader("📊 Risk Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Accounts",
    len(filtered_df)
)

col2.metric(
    "High Risk",
    (filtered_df["Risk_Level"] == "High").sum()
)

col3.metric(
    "Medium Risk",
    (filtered_df["Risk_Level"] == "Medium").sum()
)

col4.metric(
    "Low Risk",
    (filtered_df["Risk_Level"] == "Low").sum()
)

st.divider()

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📈 Overview",
        "🚨 High Risk Accounts",
        "📊 Analytics",
        "🔍 Account Investigation"
    ]
)

# Tab 1: Overview
with tab1:
    st.subheader("Account Risk Table")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

# Tab 2: High risk accounts
with tab2:
    st.subheader("🚨 High Risk Accounts")

    high_risk_df = filtered_df[
        filtered_df["Risk_Level"] == "High"
    ].sort_values("anomaly_score")

    if high_risk_df.empty:
        st.success("No high-risk accounts in current filter.")
    else:
        st.dataframe(
            high_risk_df,
            use_container_width=True,
            hide_index=True
        )

        csv = high_risk_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download High Risk Accounts",
            data=csv,
            file_name="prism_high_risk_accounts.csv",
            mime="text/csv"
        )

# Tab 3: Analytics
with tab3:
    st.subheader("📊 Risk Analytics")

    col1, col2 = st.columns(2)

    with col1:
        fig1, ax1 = plt.subplots(figsize=(7, 4))
        sns.countplot(
            x="Risk_Level",
            data=filtered_df,
            order=["High", "Medium", "Low"],
            palette=["#d62728", "#ff7f0e", "#2ca02c"],
            ax=ax1
        )
        ax1.set_title("Accounts by Risk Level")
        ax1.set_xlabel("Risk Level")
        ax1.set_ylabel("Number of Accounts")
        st.pyplot(fig1)

    with col2:
        top_risky = filtered_df.sort_values(
            "anomaly_score"
        ).head(10)

        fig2, ax2 = plt.subplots(figsize=(7, 4))
        sns.barplot(
            x="anomaly_score",
            y="Account_Number_Masked",
            data=top_risky,
            palette="Reds_r",
            ax=ax2
        )
        ax2.set_title("Top 10 Riskiest Accounts")
        ax2.set_xlabel("Anomaly Score")
        ax2.set_ylabel("Account")
        st.pyplot(fig2)

    fig3, ax3 = plt.subplots(figsize=(10, 4))
    sns.histplot(
        filtered_df["anomaly_score"],
        bins=25,
        kde=True,
        color="#1f4e79",
        ax=ax3
    )
    ax3.set_title("Anomaly Score Distribution")
    ax3.set_xlabel("Anomaly Score")
    ax3.set_ylabel("Number of Accounts")
    st.pyplot(fig3)

# Tab 4: Account investigation
with tab4:
    st.subheader("🔍 Account Investigation")

    account = st.selectbox(
        "Select Account",
        filtered_df["Account_Number_Masked"].unique()
    )

    account_data = filtered_df[
        filtered_df["Account_Number_Masked"] == account
    ]

    st.write("### Account Details")

    st.dataframe(
        account_data,
        use_container_width=True,
        hide_index=True
    )

    st.write("### Risk Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Risk Level",
        account_data["Risk_Level"].iloc[0]
    )

    col2.metric(
        "Total Alerts",
        int(account_data["alert_count"].iloc[0])
    )

    col3.metric(
        "Total Amount",
        f"₹{account_data['total_amount'].iloc[0]:,.0f}"
    )