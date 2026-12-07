import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv("../datasets/synthetic_indian_upi_fraud_data.csv")

print("Columns in UPI dataset:")
print(df.columns)

# -------- DATA CLEANING -------- #

# Convert TransactionFrequency like "5/day" -> 5
df['TransactionFrequency'] = df['TransactionFrequency'].str.replace('/day', '', regex=False).astype(int)

# Convert Yes/No columns to 1/0
binary_cols = ['UnusualLocation', 'UnusualAmount', 'NewDevice']
for col in binary_cols:
    df[col] = df[col].map({'Yes': 1, 'No': 0})

# Fill missing values
df.fillna(0, inplace=True)

# -------- FEATURES & TARGET -------- #

X = df[['Amount',
        'AvgTransactionAmount',
        'TransactionFrequency',
        'UnusualLocation',
        'UnusualAmount',
        'NewDevice',
        'FailedAttempts']]

y = df['FraudFlag']

# -------- MODEL TRAINING -------- #

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

# Save model
joblib.dump(model, "../models/upi_model.pkl")

print("✅ UPI fraud model trained successfully")

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# =========================
# UPI FRAUD MODEL
# =========================

df_upi = pd.read_csv("../datasets/synthetic_indian_upi_fraud_data.csv")

print("Columns in UPI dataset:")
print(df_upi.columns)

# Data cleaning
df_upi['TransactionFrequency'] = (
    df_upi['TransactionFrequency']
    .str.replace('/day', '', regex=False)
    .astype(int)
)

binary_cols = ['UnusualLocation', 'UnusualAmount', 'NewDevice']
for col in binary_cols:
    df_upi[col] = df_upi[col].map({'Yes': 1, 'No': 0})

df_upi.fillna(0, inplace=True)

X_upi = df_upi[['Amount',
                'AvgTransactionAmount',
                'TransactionFrequency',
                'UnusualLocation',
                'UnusualAmount',
                'NewDevice',
                'FailedAttempts']]

y_upi = df_upi['FraudFlag']

upi_model = RandomForestClassifier(random_state=42)
upi_model.fit(X_upi, y_upi)

joblib.dump(upi_model, "../models/upi_model.pkl")

print("✅ UPI fraud model trained successfully")

# =========================
# CREDIT CARD FRAUD MODEL
# =========================

df_card = pd.read_csv("../datasets/creditcard.csv")

print("\nColumns in Credit Card dataset:")
print(df_card.columns)

X_card = df_card[['Amount']]
y_card = df_card['Class']

card_model = RandomForestClassifier(random_state=42)
card_model.fit(X_card, y_card)

joblib.dump(card_model, "../models/card_model.pkl")

print("✅ Credit Card fraud model trained successfully")

from sklearn.linear_model import LogisticRegression

# =========================
# QR FRAUD MODEL (LABEL-BASED)
# =========================

df_qr = pd.read_csv("../datasets/qr_labels.csv")

X_qr = df_qr[['label']]   # simple feature
y_qr = df_qr['label']

qr_model = LogisticRegression()
qr_model.fit(X_qr, y_qr)

joblib.dump(qr_model, "../models/qr_model.pkl")

print("✅ QR fraud model trained successfully")

