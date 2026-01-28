# AI-Powered SaaS Business Intelligence Assistant

An end-to-end AI-powered Business Intelligence system designed to analyze SaaS customer data, predict churn, forecast future risk, and generate business-friendly insights using machine learning and LLM-style explanations.

---

## 🚀 Project Overview

This project simulates a real-world internal BI tool used by SaaS companies to:
- Understand customer churn behavior
- Identify key churn drivers
- Predict churn risk using machine learning
- Forecast churn trends across the customer lifecycle
- Translate analytical outputs into actionable business insights

---

## 🧠 System Architecture

Data Ingestion → Data Cleaning → EDA → ML Models → Forecasting → LLM Insight Layer → Streamlit App

---

## 🔍 Key Features

- **Exploratory Data Analysis (EDA):** Identified churn drivers such as contract type, tenure, and monthly charges  
- **Machine Learning Models:**  
  - Logistic Regression (baseline, explainable)  
  - Random Forest (non-linear patterns, feature importance)  
- **Forecasting:**  
  - Time-series forecasting of churn volume using customer tenure as a lifecycle proxy  
- **LLM Insight Layer:**  
  - Designed an LLM-based explanation system to convert analytical outputs into natural-language business insights (simulated)  
- **Interactive Web App:**  
  - Streamlit-based dashboard with KPIs, visualizations, and AI-generated insights  

---

## 🛠 Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Statsmodels
- Matplotlib, Seaborn
- Streamlit
- OpenAI API (architecture designed, responses simulated)

---

## 📊 Use Case

This system can support:
- Customer retention strategy
- Risk-based customer segmentation
- Revenue stability planning
- Executive-level reporting with AI-assisted explanations

---

## ⚠️ Notes

- The dataset does not include timestamps; customer tenure was used as a lifecycle proxy for forecasting.
- LLM responses are simulated to demonstrate architecture without API dependency.

---

## 📌 Status

✅ Completed MVP  
🚧 Future work: live LLM API integration, cloud deployment

