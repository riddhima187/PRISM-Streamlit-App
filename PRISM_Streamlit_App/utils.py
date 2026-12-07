import pandas as pd
import numpy as np
import joblib


def load_account_features():
    df = pd.read_csv("data/account_features.csv")
    return df


def load_saved_model():
    scaler = joblib.load("model/scaler.pkl")
    model = joblib.load("model/isolation_forest.pkl")
    return scaler, model


def prepare_risk_levels(df):
    def risk_level(score):
        if score <= df["anomaly_score"].quantile(0.15):
            return "High"
        elif score <= df["anomaly_score"].quantile(0.50):
            return "Medium"
        else:
            return "Low"

    df["Risk_Level"] = df["anomaly_score"].apply(risk_level)
    return df