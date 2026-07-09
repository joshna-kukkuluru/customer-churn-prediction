import streamlit as st
import requests
import os


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Customer Churn Prediction Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# Configuration
# -----------------------------
API_URL = os.getenv(
    "API_URL",
    "https://customer-churn-api-w701.onrender.com/predict"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main{
    background-color:#f8fafc;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

h1{
    color:#1E3A8A;
}

.stButton>button{
    width:100%;
    background:#2563EB;
    color:white;
    border-radius:10px;
    height:3em;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1D4ED8;
    color:white;
}

.metric-card{
    background:white;
    padding:20px;
    border-radius:12px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.08);
    text-align:center;
}

.footer{
    text-align:center;
    color:gray;
    padding-top:30px;
}
.info-card{
    border-radius:10px;
}

.result-card{
    padding:20px;
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("📋 Project Information")

    st.markdown("---")

    st.markdown("""
### 👨‍💻 Developer
**Joshna K**

### 🤖 Model
Logistic Regression

### 📊 Features
32

### 🐍 Backend
Flask REST API

### 🎨 Frontend
Streamlit

### 🐳 Deployment
Docker

### 🔖 Version
1.0.0
""")

    st.markdown("---")

    st.info(
        "This dashboard predicts whether a telecom customer "
        "is likely to churn based on customer profile and service details."
    )

# -----------------------------
# Header
# -----------------------------
st.title("📊 Customer Churn Prediction Dashboard")

st.write(
    """
Predict whether a telecom customer is likely to leave the service
using a Machine Learning model deployed with **Flask**, **Streamlit** and **Docker**.
"""
)

# -----------------------------
# Metrics
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="📈 Model Accuracy",
        value="94%"
    )

with col2:
    st.metric(
        label="🧠 Algorithm",
        value="Logistic Regression"
    )

with col3:
    st.metric(
        label="📋 Total Features",
        value="32"
    )

st.divider()

# -----------------------------
# Customer Information
# -----------------------------

st.subheader("👤 Customer Information")

col1, col2 = st.columns(2)

with col1:

    count = st.number_input(
        "Customer Count",
        min_value=0,
        value=1
    )

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    senior_citizen = st.selectbox(
        "Senior Citizen",
        ["No", "Yes"]
    )

    partner = st.selectbox(
        "Partner",
        ["No", "Yes"]
    )

with col2:

    dependents = st.selectbox(
        "Dependents",
        ["No", "Yes"]
    )

    phone_service = st.selectbox(
        "Phone Service",
        ["No", "Yes"]
    )

    multiple_lines = st.selectbox(
        "Multiple Lines",
        [
            "No phone service",
            "No",
            "Yes"
        ]
    )
# ----------------------------------------------------
# Account Information
# ----------------------------------------------------

st.divider()

st.subheader("📅 Account Information")

col1, col2 = st.columns(2)

with col1:

    tenure = st.number_input(
        "Tenure (Months)",
        min_value=0,
        max_value=100,
        value=12
    )

    cltv = st.number_input(
        "Customer Lifetime Value (CLTV)",
        min_value=0,
        value=5000
    )

with col2:

    monthly_charges = st.number_input(
        "Monthly Charges ($)",
        min_value=0.0,
        value=70.0
    )

    total_charges = st.number_input(
        "Total Charges ($)",
        min_value=0.0,
        value=1000.0
    )

# ----------------------------------------------------
# Internet Services
# ----------------------------------------------------

st.divider()

st.subheader("🌐 Internet Services")

col1, col2 = st.columns(2)

with col1:

    internet_service = st.selectbox(
        "Internet Service",
        [
            "DSL",
            "Fiber optic",
            "No"
        ]
    )

    online_security = st.selectbox(
        "Online Security",
        [
            "No internet service",
            "No",
            "Yes"
        ]
    )

    online_backup = st.selectbox(
        "Online Backup",
        [
            "No internet service",
            "No",
            "Yes"
        ]
    )

with col2:

    device_protection = st.selectbox(
        "Device Protection",
        [
            "No internet service",
            "No",
            "Yes"
        ]
    )

    tech_support = st.selectbox(
        "Tech Support",
        [
            "No internet service",
            "No",
            "Yes"
        ]
    )

# ----------------------------------------------------
# Streaming Services
# ----------------------------------------------------

st.divider()

st.subheader("📺 Streaming Services")

col1, col2 = st.columns(2)

with col1:

    streaming_tv = st.selectbox(
        "Streaming TV",
        [
            "No internet service",
            "No",
            "Yes"
        ]
    )

with col2:

    streaming_movies = st.selectbox(
        "Streaming Movies",
        [
            "No internet service",
            "No",
            "Yes"
        ]
    )

# ----------------------------------------------------
# Billing Information
# ----------------------------------------------------

st.divider()

st.subheader("💳 Billing Information")

col1, col2 = st.columns(2)

with col1:

    contract = st.selectbox(
        "Contract",
        [
            "Month-to-month",
            "One year",
            "Two year"
        ]
    )

    paperless_billing = st.selectbox(
        "Paperless Billing",
        [
            "No",
            "Yes"
        ]
    )

with col2:

    payment_method = st.selectbox(
        "Payment Method",
        [
            "Bank transfer (automatic)",
            "Credit card (automatic)",
            "Electronic check",
            "Mailed check"
        ]
    )

st.divider()
# ----------------------------------------------------
# Predict Button
# ----------------------------------------------------

if st.button("🚀 Predict Customer Churn"):

    features = [

        # Numerical Features
        count,
        tenure,
        monthly_charges,
        total_charges,
        cltv,

        # Gender
        1 if gender == "Male" else 0,

        # Senior Citizen
        1 if senior_citizen == "Yes" else 0,

        # Partner
        1 if partner == "Yes" else 0,

        # Dependents
        1 if dependents == "Yes" else 0,

        # Phone Service
        1 if phone_service == "Yes" else 0,

        # Multiple Lines
        1 if multiple_lines == "No phone service" else 0,
        1 if multiple_lines == "Yes" else 0,

        # Internet Service
        1 if internet_service == "Fiber optic" else 0,
        1 if internet_service == "No" else 0,

        # Online Security
        1 if online_security == "No internet service" else 0,
        1 if online_security == "Yes" else 0,

        # Online Backup
        1 if online_backup == "No internet service" else 0,
        1 if online_backup == "Yes" else 0,

        # Device Protection
        1 if device_protection == "No internet service" else 0,
        1 if device_protection == "Yes" else 0,

        # Tech Support
        1 if tech_support == "No internet service" else 0,
        1 if tech_support == "Yes" else 0,

        # Streaming TV
        1 if streaming_tv == "No internet service" else 0,
        1 if streaming_tv == "Yes" else 0,

        # Streaming Movies
        1 if streaming_movies == "No internet service" else 0,
        1 if streaming_movies == "Yes" else 0,

        # Contract
        1 if contract == "One year" else 0,
        1 if contract == "Two year" else 0,

        # Paperless Billing
        1 if paperless_billing == "Yes" else 0,

        # Payment Method
        1 if payment_method == "Credit card (automatic)" else 0,
        1 if payment_method == "Electronic check" else 0,
        1 if payment_method == "Mailed check" else 0

    ]

    try:

        with st.spinner("🔄 Predicting customer churn..."):

            response = requests.post(
                API_URL,
                json={"features": features},
                timeout=10
            )

        if response.status_code == 200:

            result = response.json()

            prediction = result["prediction"]

            st.divider()

            st.subheader("📊 Prediction Result")

            if prediction == 1:

                st.error(
                    """
### 🔴 HIGH CHURN RISK

The customer is **likely to churn**.

Consider offering:

- 🎁 Loyalty Rewards
- 💰 Discounts
- 📞 Customer Follow-up
- ⭐ Better Service Plans
"""
                )

            else:

                st.success(
                    """
### 🟢 LOW CHURN RISK

The customer is **likely to stay**.

Customer retention probability is good.
"""
                )

        else:

            st.error(
                f"""
Backend API Error

Status Code:

{response.status_code}
"""
            )

    except requests.exceptions.ConnectionError:

        st.error(
            """
❌ Unable to connect to Flask API.

Please ensure the backend server is running.
"""
        )

    except requests.exceptions.Timeout:

        st.error(
            """
⏳ Request timed out.

Please try again.
"""
        )

    except Exception as e:

        st.error(f"Unexpected Error:\n\n{e}")

# ----------------------------------------------------
# Footer
# ----------------------------------------------------

st.divider()

col1, col2 = st.columns(2)

with col1:

    st.info(
        """
### 📌 Project Summary

- Machine Learning Model
- Flask REST API
- Streamlit Dashboard
- Docker Containerized
- End-to-End AI Deployment
"""
    )

with col2:

    st.success(
        """
### 🛠 Technology Stack

- Python
- Scikit-Learn
- Flask
- Streamlit
- Docker
- Joblib
"""
    )

st.divider()

st.markdown(
    """
<div class="footer">

<h4>📊 Customer Churn Prediction Dashboard</h4>

<p>
AI Deployment Capstone Project
</p>

<p>

Developed by <b>Joshna K</b>

</p>

<p>

Flask • Streamlit • Docker • Scikit-Learn

</p>

<p>

Version 1.0.0

</p>

</div>
""",
unsafe_allow_html=True
)