🔐 AI-Powered UPI Fraud Detection System
Using Artificial Intelligence & Machine Learning

An end-to-end AI-based fraud detection web application that identifies fraudulent UPI transactions, credit card transactions, and malicious QR codes using Machine Learning + rule-based intelligence.

This project is designed for academic submission, real-world demonstration, and future scalability.

📌 Problem Statement

With the rapid growth of digital payments (UPI, cards, QR codes), fraud cases such as fake payment links, malicious QR codes, and unauthorized transactions are increasing.

Traditional systems fail to:

Detect fraud in real time

Explain why a transaction is risky

Adapt to new fraud patterns

This project solves these problems using AI + Hybrid Logic.

🎯 Objectives

Detect fraudulent UPI transactions

Identify high-risk credit card payments

Detect malicious QR codes and URLs

Provide clear, explainable AI results

Build a user-friendly web interface

Ensure zero-cost implementation

🚀 Features
✅ UPI Fraud Detection

Inputs

UPI ID (conceptual)

Transaction amount

Average transaction amount

Transaction frequency

Unusual location

New device

Failed attempts

Detection Logic

Machine Learning model

Rule-based high-risk override

Hybrid AI decision

Output

✅ Safe Transaction

🚨 Fraud Transaction (with explanation)

✅ Credit Card Fraud Detection

Inputs

Transaction amount

Device & location (logical abstraction)

Logic

Rule-based high-amount detection

ML fallback for normal amounts

Output

Fraud / Genuine transaction result

✅ QR Code Fraud Detection

Supports

QR URLs

QR images (any size / format)

Logic

Trusted domain whitelisting

ML-based detection for unknown domains

Output

✅ Safe QR Code

🚨 Malicious QR Code

🧠 Technology Stack
Backend

Python

Flask

Flask-CORS

Machine Learning

Random Forest Classifier

Logistic Regression

Hybrid rule-based logic

QR Processing

OpenCV

Pyzbar

Pillow

Data Handling

Pandas

NumPy

Joblib

📂 Project Structure
upi-fraud-detection/
│
├── backend/
│   ├── app.py
│   ├── train_models.py
│   ├── create_qr_urls.py
│   ├── extract_qr_urls.py
│   ├── requirements.txt
│   ├── README.md
│   │
│   ├── models/
│   │   ├── upi_model.pkl
│   │   ├── card_model.pkl
│   │   └── qr_model.pkl
│   │
│   ├── utils/
│   │   ├── explain.py
│   │   └── qr_utils.py
│
├── datasets/
│   ├── synthetic_indian_upi_fraud_data.csv
│   ├── creditcard.csv
│   ├── qr_labels.csv
│   └── malicious/
│
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js

⚙️ Installation & Setup
1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Train models
python train_models.py

3️⃣ Run backend
python app.py


Backend runs at:

http://127.0.0.1:5000

🌐 How the System Works

User enters transaction / QR details

Frontend sends request to Flask backend

Backend:

Applies rule-based risk checks

Uses ML model for prediction

AI returns:

Fraud / Safe

Human-readable explanation

📊 Datasets Used

UPI Fraud Dataset (Synthetic Indian UPI transactions)

Credit Card Fraud Dataset (Kaggle)

QR Code Dataset (Malicious & benign URLs)

🔍 Results

Accurate fraud detection

Low false positives

Explainable AI decisions

Real-time response

🚧 Limitations

Uses synthetic & public datasets

Not connected to live banking APIs

Deployment required for public access

🔮 Future Enhancements

User authentication & login system

Mobile app integration

Live transaction streaming

Deep learning models

Cloud deployment

👨‍🎓 Academic Use

✔ Final year project
✔ Mini project
✔ AI / ML lab
✔ Viva & demo

📜 License

This project is for educational and research purposes only.

✅ Status

✔ Backend completed
✔ Models trained
✔ APIs working
✔ Ready for frontend deployment

🔥 Conclusion

This project demonstrates how AI + Machine Learning can effectively detect financial fraud in modern digital payment systems with accu3racy, explainability, and scalability.

🎉 Congratulations

Your backend + documentation are now professionally complete.