# 📊 Customer Churn Prediction System

> An End-to-End Machine Learning Deployment Project built using **Flask**, **Streamlit**, **Docker**, and **Scikit-Learn**.

---

## 📖 Project Overview

Customer churn is one of the biggest challenges faced by subscription-based businesses such as telecommunications, banking, insurance, and online services. Losing existing customers increases acquisition costs and directly affects business revenue.

This project predicts whether a customer is likely to **stay** or **churn** based on customer demographics, account details, services subscribed, and billing information.

The project demonstrates the complete Machine Learning lifecycle—from data preprocessing and model training to API development, user interface creation, Docker containerization, and deployment-ready architecture.

---
# 🌐 Live Demo

## Streamlit Dashboard
https://customer-churn-dashboard-bckl.onrender.com

## Flask API
https://customer-churn-api-w701.onrender.com

## GitHub Repository
https://github.com/joshna-kukkuluru/customer-churn-prediction

## 🎯 Objectives

- Build a Machine Learning model to predict customer churn.
- Perform data preprocessing and feature engineering.
- Compare multiple Machine Learning algorithms.
- Select the best-performing model for deployment.
- Develop a REST API using Flask.
- Create an interactive dashboard using Streamlit.
- Containerize the application using Docker.
- Build a deployment-ready AI application following industry best practices.

---

## ✨ Key Features

- 🔹 Customer Churn Prediction using Machine Learning
- 🔹 Complete Data Preprocessing Pipeline
- 🔹 Feature Engineering
- 🔹 Multiple Model Comparison
- 🔹 Logistic Regression Model Deployment
- 🔹 REST API using Flask
- 🔹 Interactive Dashboard using Streamlit
- 🔹 Input Validation
- 🔹 Error Handling
- 🔹 Application Logging
- 🔹 Model Serialization using Joblib
- 🔹 Docker Support
- 🔹 Deployment Ready Project Structure

---

## 🛠️ Technologies Used

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Machine Learning | Scikit-Learn |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib |
| Backend | Flask |
| Frontend | Streamlit |
| Model Serialization | Joblib |
| Containerization | Docker |
| Version Control | Git & GitHub |

---
## 📂 Project Structure

```text
AI-Deployment-Capstone/
│
├── app/
│   ├── main.py
│   ├── routes.py
│   ├── prediction.py
│   ├── preprocessing.py
│   ├── config.py
│   └── utils.py
│
├── model/
│   ├── churn_model.pkl
│   ├── scaler.pkl
│   └── columns.pkl
│
├── notebooks/
│   └── customer_churn.ipynb
│
├── streamlit_app/
│   └── app.py
│
├── data/
│   └── Telco_customer_churn.csv
│
├── logs/
│   └── app.log
│
├── tests/
│
├── screenshots/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── LICENSE
```

---

# 📊 Dataset Information

| Attribute | Details |
|-----------|---------|
| Dataset Name | Telco Customer Churn |
| Domain | Telecommunications |
| Records | 7,043 Customers |
| Features | 32 Features (after preprocessing) |
| Target Variable | Churn |
| Task | Binary Classification |

### Dataset Description

The dataset contains customer demographics, subscribed services, account information, and billing details. The objective is to predict whether a customer is likely to leave the company (Churn) or continue using the service (Stay).

---

# 🔄 Machine Learning Workflow

The project follows an end-to-end Machine Learning workflow:

1. Data Collection
2. Data Understanding
3. Exploratory Data Analysis (EDA)
4. Data Cleaning
5. Missing Value Handling
6. Feature Engineering
7. Feature Encoding
8. Train-Test Split
9. Feature Scaling
10. Model Training
11. Model Evaluation
12. Model Comparison
13. Model Serialization
14. Flask API Development
15. Streamlit Dashboard
16. Docker Containerization

---

# 🤖 Machine Learning Models Compared

The following machine learning algorithms were evaluated to identify the most suitable model for deployment.

| Model | Purpose |
|--------|---------|
| Logistic Regression | Final Selected Model |
| Decision Tree Classifier | Performance Comparison |
| Random Forest Classifier | Performance Comparison |

---

# 📈 Model Comparison

| Model | Accuracy |
|--------|----------|
| Logistic Regression | **80.13** |
| Decision Tree | **73.39** |
| Random Forest | **79.77** |

---

# ✅ Final Model Selection

Although multiple machine learning models were evaluated, **Logistic Regression** was selected as the final deployment model because it provides:

- High prediction accuracy
- Fast prediction speed
- Low computational cost
- Easy interpretation
- Better deployment efficiency
- Suitable for binary classification problems

This model was serialized using **Joblib** and integrated with the Flask REST API for real-time predictions.

---
# 🌐 REST API Endpoints

The Flask application exposes the following REST API endpoints.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API Home Page |
| GET | `/health` | Check API Health Status |
| GET | `/features` | Display Model Features |
| POST | `/predict` | Predict Customer Churn |

---

# 📨 Sample Prediction Request

### Request

```json
{
    "features": [
        1,
        0,
        1,
        ...
    ]
}
```

### Response

```json
{
    "status": "success",
    "prediction": 0
}
```

> **Prediction Meaning**
>
> - `0` → Customer is likely to Stay
> - `1` → Customer is likely to Churn

---

# 💻 Streamlit Dashboard

The project includes an interactive Streamlit dashboard that allows users to enter customer information and instantly receive churn predictions from the deployed Flask API.

### Dashboard Features

- Interactive User Interface
- Customer Information Form
- Real-time Prediction
- Error Handling
- Loading Spinner
- Responsive Layout
- Professional Dashboard Design

---

# 🐳 Docker Support

The application is fully containerized using Docker.

### Build Docker Image

```bash
docker compose build
```

### Run Docker Container

```bash
docker compose up
```

### Stop Docker Container

```bash
docker compose down
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone <https://github.com/joshna-kukkuluru/customer-churn-prediction>
```

---

## Navigate to Project

```bash
cd AI-Deployment-Capstone
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Flask API

```bash
python app/main.py
```

The API will start on:

```text
http://127.0.0.1:5000
```

---

# ▶️ Run the Streamlit Dashboard

Open a new terminal and run:

```bash
streamlit run streamlit_app/app.py
```

The dashboard will open in your browser.

---
## 🧪 API Testing

Basic API tests are included inside the `tests/` folder.

Run the tests using:

```bash
python -m unittest tests/test_api.py
```

# 📸 Project Screenshots

## 🏠 Home Dashboard

![Home Dashboard](screenshots/home.png)

---

## 🎯 Prediction Result

![Prediction Result](screenshots/prediction.png)

---

## 🐳 Docker Container

![Docker Container](screenshots/docker.png)

---
 ## Flask API

![Flask API](screenshots/api_home.png)

---
# 📄 License

This project is licensed under the MIT License.

# 👩‍💻 Developer

**Joshna Kukkuluru**

BCA Data Science

Email:
josh7775067@gmail.com

GitHub:
https://github.com/joshna-kukkuluru

LinkedIn:
www.linkedin.com/in/joshna-kukkuluru