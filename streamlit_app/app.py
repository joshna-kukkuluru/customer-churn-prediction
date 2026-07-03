import streamlit as st
import requests
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)
st.title("📊 Customer Churn Prediction")
st.write("Enter customer details below.")
count = st.number_input("Count", min_value=0, value=1)

tenure = st.number_input(
    "Tenure Months",
    min_value=0,
    max_value=100,
    value=12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=70.0
)

total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=1000.0
)

cltv = st.number_input(
    "CLTV",
    min_value=0,
    value=5000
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
    ["No phone service", "No", "Yes"]
)

internet_service = st.selectbox(
    "Internet Service",
    ["DSL", "Fiber optic", "No"]
)

online_security = st.selectbox(
    "Online Security",
    ["No internet service", "No", "Yes"]
)

online_backup = st.selectbox(
    "Online Backup",
    ["No internet service", "No", "Yes"]
)

device_protection = st.selectbox(
    "Device Protection",
    ["No internet service", "No", "Yes"]
)

tech_support = st.selectbox(
    "Tech Support",
    ["No internet service", "No", "Yes"]
)

streaming_tv = st.selectbox(
    "Streaming TV",
    ["No internet service", "No", "Yes"]
)

streaming_movies = st.selectbox(
    "Streaming Movies",
    ["No internet service", "No", "Yes"]
)

contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

paperless_billing = st.selectbox(
    "Paperless Billing",
    ["No", "Yes"]
)

payment_method = st.selectbox(
    "Payment Method",
    [
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check"
    ]
)

if st.button("Predict Churn"):

    features = [
    count,
    tenure,
    monthly_charges,
    total_charges,
    cltv,

    1 if gender=="Male" else 0,

    1 if senior_citizen=="Yes" else 0,

    1 if partner=="Yes" else 0,

    1 if dependents=="Yes" else 0,

    1 if phone_service=="Yes" else 0,

    1 if multiple_lines=="No phone service" else 0,
    1 if multiple_lines=="Yes" else 0,

    1 if internet_service=="Fiber optic" else 0,
    1 if internet_service=="No" else 0,

    1 if online_security=="No internet service" else 0,
    1 if online_security=="Yes" else 0,

    1 if online_backup=="No internet service" else 0,
    1 if online_backup=="Yes" else 0,

    1 if device_protection=="No internet service" else 0,
    1 if device_protection=="Yes" else 0,

    1 if tech_support=="No internet service" else 0,
    1 if tech_support=="Yes" else 0,

    1 if streaming_tv=="No internet service" else 0,
    1 if streaming_tv=="Yes" else 0,

    1 if streaming_movies=="No internet service" else 0,
    1 if streaming_movies=="Yes" else 0,

    1 if contract=="One year" else 0,
    1 if contract=="Two year" else 0,

    1 if paperless_billing=="Yes" else 0,

    1 if payment_method=="Credit card (automatic)" else 0,
    1 if payment_method=="Electronic check" else 0,
    1 if payment_method=="Mailed check" else 0
]

    response = requests.post(
        "http://127.0.0.1:5000/predict",
        json={"features": features}
    )

    if response.status_code == 200:

        result = response.json()

        prediction = result["prediction"]

        if prediction == 1:
            st.error("⚠️ Prediction: Customer is likely to Churn")
        else:
            st.success("✅ Prediction: Customer is likely to Stay")

    else:
        st.error("API Error")