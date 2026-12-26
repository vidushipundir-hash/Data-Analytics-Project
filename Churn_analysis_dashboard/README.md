
# 📊 Customer Churn Analysis Dashboard

## 📌 Project Overview

Customer Churn Analysis is a Python-based Data Analytics project that analyzes customer behavior and identifies patterns related to customer churn.

The project uses randomly generated synthetic customer data and an interactive Streamlit dashboard to visualize customer retention, churn rate, contract types, payment methods and customer behavior.

The main objective is to understand why customers leave a company and identify areas where customer retention can be improved.

## 🎯 Project Objectives

- Analyze customer churn patterns.
- Calculate overall customer churn rate.
- Identify active and churned customers.
- Perform gender-wise churn analysis.
- Analyze churn based on contract types.
- Understand the relationship between monthly charges and churn.
- Analyze customer tenure and support calls.
- Build an interactive dashboard using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Matplotlib

## 📂 Project Structure

```text
Customer_Churn_Analysis/
│
├── app.py
├── requirements.txt
├── README.md
└── churn_data.csv
```

**Note:** The `churn_data.csv` file is automatically generated when the application runs.

## 📊 Dataset Information

This project uses 1,000 randomly generated customer records.

The dataset contains the following columns:

| Column | Description |
|---|---|
| CustomerID | Unique customer ID |
| Gender | Customer gender |
| Age | Customer age |
| Tenure | Customer subscription duration |
| MonthlyCharges | Monthly customer charges |
| Contract | Customer contract type |
| InternetService | Internet service type |
| PaymentMethod | Customer payment method |
| SupportCalls | Number of support calls |
| Churn | Customer churn status |
| TotalCharges | Total customer charges |

**Dataset Type:** Synthetic Random Dataset

## 📈 Dashboard Features

### 1. KPI Metrics
- Total Customers
- Churned Customers
- Active Customers
- Churn Rate

### 2. Customer Churn Distribution
Visualizes the percentage of active and churned customers.

### 3. Gender-wise Analysis
Compares customer churn between male and female customers.

### 4. Contract Analysis
Analyzes customer churn across:
- Month-to-month
- One year
- Two year

### 5. Payment Method Analysis
Analyzes churn based on different payment methods.

### 6. Customer Tenure Analysis
Visualizes how customer subscription duration relates to churn.

### 7. Monthly Charges Analysis
Compares monthly charges of active and churned customers.

### 8. Support Calls Analysis
Analyzes the relationship between support calls and customer churn.

### 9. Interactive Filters
Users can filter the dashboard based on:
- Gender
- Contract Type
- Churn Status
- Customer Tenure

### 10. Download Data
Users can download the filtered customer dataset in CSV format.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Customer_Churn_Analysis.git
```

### Step 2: Open Project Folder

```bash
cd Customer_Churn_Analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

### Step 5: Open Dashboard

The dashboard will open automatically in your browser.

If it does not open automatically, visit:

```text
http://localhost:8501
```

## 📌 Key Insights

The dashboard helps understand:

- Overall customer churn rate.
- Customer retention patterns.
- Contract types associated with higher churn.
- Relationship between customer tenure and churn.
- Payment methods used by churned customers.
- Monthly charges and customer behavior.
- Support calls and churn patterns.

**Note:** Since the dataset is randomly generated, the findings are for demonstration and learning purposes only. They should not be treated as actual business insights.

## 🚀 Future Improvements

- Implement Machine Learning for churn prediction.
- Use Logistic Regression and Random Forest.
- Predict whether a customer is likely to leave.
- Add real-world customer datasets.
- Improve dashboard design and visualization.
- Deploy the dashboard online.

## 👩‍💻 Author

**Vidushi**

MCA Student | Python | Data Analytics

## ⭐ Conclusion

This project demonstrates how Python and data visualization tools can be used to analyze customer behavior and understand churn patterns through an interactive dashboard.
