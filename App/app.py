import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns


def generate_llm_insights():
    return """
### 📌 AI-Generated Business Insights (Simulated)

**Key Reasons for Churn**
- Customers on month-to-month contracts churn significantly more.
- Short-tenure customers are at the highest risk.
- Higher monthly charges correlate with increased churn.

**Business Risks**
- Revenue instability due to early customer churn.
- Increased acquisition costs if retention is not improved.

**Recommended Actions**
- Improve onboarding experience for new customers.
- Encourage long-term contracts through incentives.
- Proactively engage high-risk customers early.
"""

@st.cache_data
def load_data():
    path = r'C:\Users\Dell\Desktop\codes\Python\ai-bi-assistant\Data\Cleaned\telco_churn.csv'
    return pd.read_csv(path)

df = load_data()

st.title("AI-Powered SaaS Business Intelligence Assistant")
st.write("Analyze churn patterns, predict risk, and generate business insights.")

total_customers = df.shape[0]
churn_rate = df["Churn"].map({"Yes":1,"No":0}).mean()

col1, col2 = st.columns(2)
col1.metric("Total Customers", total_customers)
col2.metric("Churn Rate", f"{churn_rate:.2%}")

st.subheader("Churn Distribution")

fig, ax = plt.subplots()
sns.countplot(x="Churn", data=df, ax=ax)
st.pyplot(fig)

st.subheader("Tenure vs Churn")

fig, ax = plt.subplots()
sns.boxplot(x="Churn", y="tenure", data=df, ax=ax)
st.pyplot(fig)

st.subheader("AI-Powered Insights")
st.markdown(generate_llm_insights())


