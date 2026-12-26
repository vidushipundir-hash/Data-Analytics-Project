import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Customer Churn Analysis",
    page_icon="📊",
    layout="wide"
)

# -----------------------------------
# DARK THEME CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #0E1117;
    color: #FFFFFF;
}

/* Main Content */
section[data-testid="stMain"] {
    background-color: #0E1117;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #161B22;
}

/* Dashboard Title */
h1 {
    color: #58A6FF !important;
    font-weight: bold;
}

/* Section Headings */
h2, h3 {
    color: #E6EDF3 !important;
}

/* Normal Text */
p, label, span {
    color: #C9D1D9;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #1C2333;
    border: 1px solid #30363D;
    padding: 20px;
    border-radius: 12px;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #58A6FF;
}

/* Metric Labels */
div[data-testid="stMetricLabel"] {
    color: #C9D1D9;
}

/* Buttons */
.stDownloadButton button {
    background-color: #238636;
    color: white;
    border-radius: 8px;
    border: none;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    background-color: #161B22;
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #30363D;
}

/* Selectbox and Multiselect */
div[data-baseweb="select"] {
    background-color: #1C2333;
}

/* Slider */
div[data-testid="stSlider"] {
    color: #58A6FF;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# 2. GENERATE RANDOM CUSTOMER DATA
# -----------------------------------

@st.cache_data
def generate_data():

    np.random.seed(42)

    n = 1000

    data = pd.DataFrame({

        "CustomerID": [
            f"CUST{i:04d}" for i in range(1, n + 1)
        ],

        "Gender": np.random.choice(
            ["Male", "Female"], n
        ),

        "Age": np.random.randint(18, 70, n),

        "Tenure": np.random.randint(1, 73, n),

        "MonthlyCharges": np.random.randint(
            20, 120, n
        ),

        "Contract": np.random.choice(
            ["Month-to-month", "One year", "Two year"],
            n,
            p=[0.55, 0.25, 0.20]
        ),

        "InternetService": np.random.choice(
            ["DSL", "Fiber optic", "No Internet"],
            n
        ),

        "PaymentMethod": np.random.choice(
            ["Electronic check", "Credit card",
             "Bank transfer", "Mailed check"],
            n
        ),

        "SupportCalls": np.random.randint(0, 10, n)

    })

    # Churn probability based on customer behavior
    churn_probability = (
        0.10
        + (data["Contract"] == "Month-to-month") * 0.20
        + (data["Tenure"] < 12) * 0.15
        + (data["SupportCalls"] > 5) * 0.15
        + (data["MonthlyCharges"] > 90) * 0.10
    )

    churn_probability = np.clip(
        churn_probability, 0.05, 0.90
    )

    data["Churn"] = np.where(
        np.random.random(n) < churn_probability,
        "Yes",
        "No"
    )

    # Total charges
    data["TotalCharges"] = (
        data["MonthlyCharges"] * data["Tenure"]
    )

    # Save generated dataset
    data.to_csv("churn_data.csv", index=False)

    return data


df = generate_data()

# -----------------------------------
# 3. DASHBOARD TITLE
# -----------------------------------

st.title("📊 Customer Churn Analysis Dashboard")

st.markdown(
    "### Customer Retention and Churn Performance Analysis"
)

st.markdown(
    "This dashboard analyzes customer behavior, "
    "churn rate, contracts and payment methods."
)

st.divider()

# -----------------------------------
# 4. SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("🔍 Dashboard Filters")

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    df["Gender"].unique(),
    default=list(df["Gender"].unique())
)

contract_filter = st.sidebar.multiselect(
    "Select Contract",
    df["Contract"].unique(),
    default=list(df["Contract"].unique())
)

churn_filter = st.sidebar.multiselect(
    "Select Churn Status",
    df["Churn"].unique(),
    default=list(df["Churn"].unique())
)

tenure_range = st.sidebar.slider(
    "Select Customer Tenure (Months)",
    int(df["Tenure"].min()),
    int(df["Tenure"].max()),
    (int(df["Tenure"].min()), int(df["Tenure"].max()))
)

# Apply filters
filtered_df = df[
    (df["Gender"].isin(gender_filter)) &
    (df["Contract"].isin(contract_filter)) &
    (df["Churn"].isin(churn_filter)) &
    (df["Tenure"].between(
        tenure_range[0], tenure_range[1]
    ))
]

# -----------------------------------
# 5. KPI METRICS
# -----------------------------------

total_customers = len(filtered_df)

churned_customers = len(
    filtered_df[filtered_df["Churn"] == "Yes"]
)

active_customers = len(
    filtered_df[filtered_df["Churn"] == "No"]
)

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Churned Customers",
    f"{churned_customers:,}"
)

col3.metric(
    "Active Customers",
    f"{active_customers:,}"
)

col4.metric(
    "Churn Rate",
    f"{churn_rate:.2f}%"
)

st.divider()

# -----------------------------------
# 6. CHURN DISTRIBUTION
# -----------------------------------

st.subheader("📌 Customer Churn Distribution")

col1, col2 = st.columns(2)

with col1:

    churn_counts = filtered_df["Churn"].value_counts()

    fig1 = px.pie(
        names=churn_counts.index,
        values=churn_counts.values,
        title="Churn vs Active Customers",
        hole=0.5
    )

    st.plotly_chart(
        fig1, use_container_width=True
    )

with col2:

    gender_churn = (
        filtered_df.groupby(
            ["Gender", "Churn"]
        ).size().reset_index(name="Customers")
    )

    fig2 = px.bar(
        gender_churn,
        x="Gender",
        y="Customers",
        color="Churn",
        barmode="group",
        title="Gender-wise Churn Analysis"
    )

    st.plotly_chart(
        fig2, use_container_width=True
    )

# -----------------------------------
# 7. CONTRACT ANALYSIS
# -----------------------------------

st.subheader("📄 Contract-wise Churn Analysis")

contract_churn = (
    filtered_df.groupby(
        ["Contract", "Churn"]
    ).size().reset_index(name="Customers")
)

fig3 = px.bar(
    contract_churn,
    x="Contract",
    y="Customers",
    color="Churn",
    barmode="group",
    title="Customers Churn by Contract Type",
    text="Customers"
)

st.plotly_chart(
    fig3, use_container_width=True
)

# -----------------------------------
# 8. PAYMENT METHOD ANALYSIS
# -----------------------------------

st.subheader("💳 Payment Method Analysis")

payment_churn = (
    filtered_df.groupby(
        ["PaymentMethod", "Churn"]
    ).size().reset_index(name="Customers")
)

fig4 = px.bar(
    payment_churn,
    x="PaymentMethod",
    y="Customers",
    color="Churn",
    barmode="group",
    title="Payment Method vs Churn"
)

st.plotly_chart(
    fig4, use_container_width=True
)

# -----------------------------------
# 9. TENURE ANALYSIS
# -----------------------------------

st.subheader("📅 Customer Tenure Analysis")

fig5 = px.histogram(
    filtered_df,
    x="Tenure",
    color="Churn",
    nbins=20,
    barmode="overlay",
    title="Customer Churn Based on Tenure"
)

st.plotly_chart(
    fig5, use_container_width=True
)

# -----------------------------------
# 10. MONTHLY CHARGES ANALYSIS
# -----------------------------------

st.subheader("💰 Monthly Charges Analysis")

fig6 = px.box(
    filtered_df,
    x="Churn",
    y="MonthlyCharges",
    color="Churn",
    title="Monthly Charges vs Churn"
)

st.plotly_chart(
    fig6, use_container_width=True
)

# -----------------------------------
# 11. SUPPORT CALL ANALYSIS
# -----------------------------------

st.subheader("📞 Customer Support Analysis")

support_churn = (
    filtered_df.groupby(
        ["SupportCalls", "Churn"]
    ).size().reset_index(name="Customers")
)

fig7 = px.line(
    support_churn,
    x="SupportCalls",
    y="Customers",
    color="Churn",
    markers=True,
    title="Support Calls vs Customer Churn"
)

st.plotly_chart(
    fig7, use_container_width=True
)

# -----------------------------------
# 12. CUSTOMER DATA TABLE
# -----------------------------------

st.subheader("📋 Customer Details")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------------
# 13. DOWNLOAD DATA
# -----------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Customer Data",
    data=csv,
    file_name="customer_churn_data.csv",
    mime="text/csv"
)

# -----------------------------------
# 14. FOOTER
# -----------------------------------

st.divider()

st.markdown(
    "### Customer Churn Analysis Project"
)

st.caption(
    "Developed using Python, Pandas, NumPy, "
    "Plotly and Streamlit | Random Demo Dataset"
)
