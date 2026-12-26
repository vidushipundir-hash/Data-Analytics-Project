# 🛒 E-Commerce Sales & Customer Analytics Dashboard

## 📌 Project Overview

E-Commerce Sales & Customer Analytics is an interactive data analytics dashboard developed using Python, Streamlit, Pandas, NumPy and Plotly.

This project analyzes e-commerce sales data to understand business performance, customer purchasing behavior, product performance, profitability and regional sales trends.

The dashboard provides interactive filters, visualizations, customer segmentation and business insights to support data-driven decision-making.

## 🎯 Project Objectives

- Analyze total sales, revenue and profit.
- Identify top-performing products and categories.
- Analyze monthly and yearly sales trends.
- Perform customer segmentation using RFM Analysis.
- Identify new and repeat customers.
- Analyze regional and city-wise sales performance.
- Evaluate product profitability.
- Generate downloadable sales reports.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data Cleaning and Analysis |
| NumPy | Numerical Operations |
| Plotly | Interactive Visualizations |
| Streamlit | Dashboard Development |
| CSV | Data Storage |

## ✨ Key Features

### 1. Business Performance Overview
- Total Revenue
- Total Profit
- Total Orders
- Unique Customers
- Average Order Value
- Profit Margin

### 2. Sales & Profit Analysis
- Monthly Revenue Trends
- Year-wise Sales and Profit Analysis

### 3. Product & Category Analysis
- Top 10 Products by Revenue
- Category-wise Revenue Distribution

### 4. Customer Segmentation (RFM Analysis)

Customers are divided into four segments:

- Champions
- Loyal Customers
- Potential Customers
- At Risk

RFM stands for:
- Recency: How recently a customer purchased.
- Frequency: How frequently a customer purchases.
- Monetary: How much money a customer spends.

### 5. New vs Repeat Customer Analysis
- New Customer Orders
- Repeat Customer Orders
- Revenue Comparison

### 6. Regional Performance
- Region-wise Revenue
- Top 10 Cities by Sales

### 7. Profitability Analysis
- Category-wise Sales vs Profit
- Most Profitable Category

### 8. Interactive Dashboard
- Date Range Filter
- Region Filter
- Product Category Filter
- Customer Segment Filter

### 9. Download Reports
Download filtered sales data in CSV format.

## 📂 Project Structure

```text
E-Commerce-Analytics/
│
├── app.py
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   └── orders.csv
│
├── README.md
│
└── requirements.txt
```

**Note:** CSV files are automatically generated when the application runs for the first time.

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Folder

```bash
cd E-Commerce-Analytics
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

### Step 5: Open Dashboard

The dashboard will automatically open in your browser.

Default local URL:

```text
http://localhost:8501
```

## 📊 Dataset Information

This project uses a synthetic e-commerce dataset generated using Python and NumPy.

Dataset contains:

- 1,000 Customers
- 50 Products
- 2,200 Orders
- Multiple Product Categories
- Four Geographical Regions

The dataset includes customer details, product information, order dates, quantities, discounts, sales, costs and profits.

## 💡 Business Insights

The dashboard helps identify:

- Highest revenue-generating category.
- Best-performing geographical region.
- Top-selling product.
- Most profitable product category.
- Customer purchasing patterns.
- Customer retention opportunities.

## 🚀 Future Improvements

- Integration with MySQL Database.
- Real-time sales data updates.
- Advanced customer segmentation.
- Sales forecasting using Machine Learning.
- Customer churn prediction.
- Deployment on Streamlit Community Cloud.

## 👩‍💻 Author

**Vidushi**

MCA Student | Aspiring Data Analyst & AI/ML Engineer

### Skills
Python | SQL | Pandas | NumPy | Data Analysis | Plotly | Streamlit

---

⭐ If you like this project, consider giving it a star!