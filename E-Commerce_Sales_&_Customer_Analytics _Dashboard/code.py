
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="🛒",
    layout="wide"
)

# ==========================================
# 2. DARK THEME CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #161B22;
}

h1 {
    color: #58A6FF !important;
    font-weight: bold;
}

h2, h3 {
    color: #E6EDF3 !important;
}

div[data-testid="stMetric"] {
    background-color: #1C2333;
    border: 1px solid #30363D;
    padding: 18px;
    border-radius: 12px;
}

div[data-testid="stMetricValue"] {
    color: #58A6FF;
}

.stDownloadButton button {
    background-color: #238636;
    color: white;
    border-radius: 8px;
}

hr {
    border-color: #30363D;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DATASET GENERATION
# ==========================================

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


@st.cache_data
def generate_data():

    np.random.seed(42)

    # -----------------------------
    # CUSTOMER DATA
    # -----------------------------

    n_customers = 1000

    regions = {
        "North": ["Delhi", "Meerut", "Noida", "Jaipur", "Chandigarh"],
        "South": ["Bangalore", "Chennai", "Hyderabad", "Kochi"],
        "East": ["Kolkata", "Patna", "Bhubaneswar", "Ranchi"],
        "West": ["Mumbai", "Pune", "Ahmedabad", "Surat"]
    }

    customer_records = []

    for i in range(1, n_customers + 1):

        region = np.random.choice(list(regions.keys()))
        city = np.random.choice(regions[region])

        customer_records.append({

            "CustomerID": f"CUST{i:04d}",

            "Gender": np.random.choice(
                ["Male", "Female"]
            ),

            "Age": np.random.randint(18, 65),

            "City": city,

            "Region": region,

            "SignupDate": (
                pd.Timestamp("2022-01-01")
                + pd.Timedelta(
                    days=int(np.random.randint(0, 1400))
                )
            )

        })

    customers = pd.DataFrame(customer_records)

    # -----------------------------
    # PRODUCT DATA
    # -----------------------------

    product_categories = {
        "Electronics": [
            "Laptop", "Smartphone", "Headphones",
            "Smartwatch", "Tablet"
        ],

        "Fashion": [
            "T-Shirt", "Jeans", "Shoes",
            "Jacket", "Handbag"
        ],

        "Home & Kitchen": [
            "Mixer", "Cooker", "Furniture",
            "Lamp", "Vacuum Cleaner"
        ],

        "Beauty": [
            "Face Cream", "Perfume", "Shampoo",
            "Makeup Kit", "Sunscreen"
        ],

        "Sports": [
            "Football", "Cricket Bat", "Yoga Mat",
            "Dumbbells", "Running Shoes"
        ]
    }

    product_records = []

    product_id = 1

    for category, product_names in product_categories.items():

        for product_name in product_names:

            for variation in range(1, 3):

                price = np.random.randint(300, 50000)

                product_records.append({

                    "ProductID": f"PROD{product_id:03d}",

                    "ProductName": (
                        f"{product_name} {variation}"
                    ),

                    "Category": category,

                    "UnitPrice": price,

                    "CostPrice": round(
                        price * np.random.uniform(0.55, 0.80),
                        2
                    )

                })

                product_id += 1

    products = pd.DataFrame(product_records)

    # -----------------------------
    # ORDER DATA
    # -----------------------------

    n_orders = 2200

    customer_ids = customers["CustomerID"].values

    # Some customers purchase more frequently
    weights = np.random.exponential(
        scale=1.0, size=n_customers
    )

    weights = weights / weights.sum()

    product_ids = products["ProductID"].values

    product_lookup = products.set_index("ProductID")

    order_records = []

    for order_number in range(1, n_orders + 1):

        order_id = f"ORD{order_number:05d}"

        customer_id = np.random.choice(
            customer_ids,
            p=weights
        )

        order_date = (
            pd.Timestamp("2023-01-01")
            + pd.Timedelta(
                days=int(np.random.randint(0, 1096))
            )
        )

        number_of_products = np.random.randint(1, 4)

        selected_products = np.random.choice(
            product_ids,
            size=number_of_products,
            replace=False
        )

        for selected_product in selected_products:

            product = product_lookup.loc[selected_product]

            quantity = np.random.randint(1, 5)

            discount = np.random.choice(
                [0, 0.05, 0.10, 0.15, 0.20]
            )

            unit_price = product["UnitPrice"]

            cost_price = product["CostPrice"]

            sales = (
                quantity * unit_price * (1 - discount)
            )

            cost = quantity * cost_price

            profit = sales - cost

            order_records.append({

                "OrderID": order_id,

                "OrderDate": order_date,

                "CustomerID": customer_id,

                "ProductID": selected_product,

                "ProductName": product["ProductName"],

                "Category": product["Category"],

                "Quantity": quantity,

                "UnitPrice": unit_price,

                "Discount": discount,

                "Sales": round(sales, 2),

                "Cost": round(cost, 2),

                "Profit": round(profit, 2)

            })

    orders = pd.DataFrame(order_records)

    # -----------------------------
    # MERGE CUSTOMER DATA
    # -----------------------------

    orders = orders.merge(
        customers,
        on="CustomerID",
        how="left"
    )

    # -----------------------------
    # SAVE CSV FILES
    # -----------------------------

    customers.to_csv(
        DATA_DIR / "customers.csv",
        index=False
    )

    products.to_csv(
        DATA_DIR / "products.csv",
        index=False
    )

    orders.to_csv(
        DATA_DIR / "orders.csv",
        index=False
    )

    return customers, products, orders


# ==========================================
# 4. LOAD DATA
# ==========================================

customers, products, orders = generate_data()

# ==========================================
# 5. DATA CLEANING
# ==========================================

orders = orders.drop_duplicates()

orders["OrderDate"] = pd.to_datetime(
    orders["OrderDate"]
)

orders = orders.dropna(
    subset=["OrderID", "CustomerID", "Sales"]
)

orders["Year"] = orders["OrderDate"].dt.year

orders["Month"] = orders["OrderDate"].dt.month_name()

orders["MonthYear"] = (
    orders["OrderDate"].dt.to_period("M").astype(str)
)

orders["ProfitMargin"] = np.where(
    orders["Sales"] > 0,
    (orders["Profit"] / orders["Sales"]) * 100,
    0
)

# ==========================================
# 6. RFM CUSTOMER SEGMENTATION
# ==========================================

reference_date = (
    orders["OrderDate"].max()
    + pd.Timedelta(days=1)
)

rfm = orders.groupby("CustomerID").agg(

    Recency=(
        "OrderDate",
        lambda x: (reference_date - x.max()).days
    ),

    Frequency=("OrderID", "nunique"),

    Monetary=("Sales", "sum")

).reset_index()

# Score customers from 1 to 4
# Rank is used to handle duplicate values safely

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
).astype(int)

rfm["RFM_Score"] = (
    rfm["R_Score"]
    + rfm["F_Score"]
    + rfm["M_Score"]
)

def customer_segment(score):

    if score >= 10:
        return "Champions"

    elif score >= 8:
        return "Loyal Customers"

    elif score >= 6:
        return "Potential Customers"

    else:
        return "At Risk"

rfm["Segment"] = rfm["RFM_Score"].apply(
    customer_segment
)

orders = orders.merge(
    rfm[["CustomerID", "Segment"]],
    on="CustomerID",
    how="left"
)

# ==========================================
# 7. CUSTOMER PURCHASE ANALYSIS
# ==========================================

customer_orders = (
    orders.groupby("CustomerID")["OrderID"]
    .nunique()
    .reset_index(name="TotalOrders")
)

repeat_customers = len(
    customer_orders[
        customer_orders["TotalOrders"] > 1
    ]
)

total_unique_customers = (
    orders["CustomerID"].nunique()
)

repeat_rate = (
    repeat_customers / total_unique_customers * 100
    if total_unique_customers > 0 else 0
)

# First purchase date of each customer
first_purchase = (
    orders.groupby("CustomerID")["OrderDate"]
    .min()
    .reset_index(name="FirstPurchase")
)

orders = orders.merge(
    first_purchase,
    on="CustomerID",
    how="left"
)

orders["CustomerType"] = np.where(
    orders["OrderDate"] == orders["FirstPurchase"],
    "New Customer",
    "Repeat Customer"
)

# ==========================================
# 8. DASHBOARD TITLE
# ==========================================

st.title("🛒 E-Commerce Sales & Customer Analytics")

st.markdown(
    "### Sales Performance | Customer Segmentation | Business Insights"
)

st.caption(
    "Interactive analytics dashboard built using Python, "
    "Pandas, NumPy, Plotly and Streamlit."
)

st.divider()

# ==========================================
# 9. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🔍 Dashboard Filters")

min_date = orders["OrderDate"].min().date()
max_date = orders["OrderDate"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

region_filter = st.sidebar.multiselect(
    "Select Region",
    sorted(orders["Region"].unique()),
    default=sorted(orders["Region"].unique())
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    sorted(orders["Category"].unique()),
    default=sorted(orders["Category"].unique())
)

segment_filter = st.sidebar.multiselect(
    "Select Customer Segment",
    sorted(orders["Segment"].unique()),
    default=sorted(orders["Segment"].unique())
)

# Handle date selection
if len(date_range) == 2:

    start_date, end_date = date_range

else:

    start_date = date_range[0]
    end_date = date_range[0]

# Apply filters
filtered_df = orders[
    (orders["OrderDate"].dt.date >= start_date) &
    (orders["OrderDate"].dt.date <= end_date) &
    (orders["Region"].isin(region_filter)) &
    (orders["Category"].isin(category_filter)) &
    (orders["Segment"].isin(segment_filter))
].copy()

# ==========================================
# 10. KPI CALCULATIONS
# ==========================================

total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_orders = filtered_df["OrderID"].nunique()

total_customers = filtered_df["CustomerID"].nunique()

average_order_value = (
    total_sales / total_orders
    if total_orders > 0 else 0
)

profit_margin = (
    total_profit / total_sales * 100
    if total_sales > 0 else 0
)

# ==========================================
# 11. KPI CARDS
# ==========================================

st.subheader("📊 Business Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Revenue",
    f"₹{total_sales:,.0f}"
)

c2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

c3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c4.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

c5, c6 = st.columns(2)

c5.metric(
    "Average Order Value",
    f"₹{average_order_value:,.2f}"
)

c6.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

st.divider()

# ==========================================
# 12. SALES AND PROFIT ANALYSIS
# ==========================================

st.subheader("💰 Sales & Profit Analysis")

col1, col2 = st.columns(2)

with col1:

    monthly_sales = (
        filtered_df.groupby("MonthYear")["Sales"]
        .sum()
        .reset_index()
    )

    fig1 = px.line(
        monthly_sales,
        x="MonthYear",
        y="Sales",
        markers=True,
        title="Monthly Revenue Trend",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

with col2:

    yearly_sales = (
        filtered_df.groupby("Year")[
            ["Sales", "Profit"]
        ].sum().reset_index()
    )

    yearly_sales["Year"] = (
        yearly_sales["Year"].astype(str)
    )

    fig2 = px.bar(
        yearly_sales,
        x="Year",
        y=["Sales", "Profit"],
        barmode="group",
        title="Year-wise Sales and Profit",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ==========================================
# 13. PRODUCT AND CATEGORY ANALYSIS
# ==========================================

st.subheader("📦 Product & Category Analysis")

col1, col2 = st.columns(2)

with col1:

    top_products = (
        filtered_df.groupby("ProductName")["Sales"]
        .sum()
        .nlargest(10)
        .reset_index()
        .sort_values("Sales")
    )

    fig3 = px.bar(
        top_products,
        x="Sales",
        y="ProductName",
        orientation="h",
        title="Top 10 Products by Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

with col2:

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig4 = px.pie(
        category_sales,
        names="Category",
        values="Sales",
        hole=0.5,
        title="Category-wise Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

# ==========================================
# 14. CUSTOMER SEGMENTATION ANALYSIS
# ==========================================

st.subheader("👥 Customer Segmentation - RFM Analysis")

col1, col2 = st.columns(2)

with col1:

    filtered_customer_ids = (
        filtered_df["CustomerID"].unique()
    )

    segment_data = rfm[
        rfm["CustomerID"].isin(filtered_customer_ids)
    ]

    segment_counts = (
        segment_data["Segment"]
        .value_counts()
        .reset_index()
    )

    segment_counts.columns = [
        "Segment", "Customers"
    ]

    fig5 = px.pie(
        segment_counts,
        names="Segment",
        values="Customers",
        hole=0.5,
        title="Customer Segments",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig5,
        use_container_width=True
    )

with col2:

    segment_revenue = (
        filtered_df.groupby("Segment")["Sales"]
        .sum()
        .reset_index()
    )

    fig6 = px.bar(
        segment_revenue,
        x="Segment",
        y="Sales",
        color="Segment",
        title="Revenue by Customer Segment",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig6,
        use_container_width=True
    )

# ==========================================
# 15. NEW VS REPEAT CUSTOMERS
# ==========================================

st.subheader("🔁 New vs Repeat Customer Analysis")

customer_type_data = (
    filtered_df.groupby("CustomerType")
    .agg(
        Orders=("OrderID", "nunique"),
        Revenue=("Sales", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:

    fig7 = px.pie(
        customer_type_data,
        names="CustomerType",
        values="Orders",
        hole=0.5,
        title="New vs Repeat Customer Orders",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig7,
        use_container_width=True
    )

with col2:

    fig8 = px.bar(
        customer_type_data,
        x="CustomerType",
        y="Revenue",
        color="CustomerType",
        title="Revenue from Customer Type",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig8,
        use_container_width=True
    )

# ==========================================
# 16. REGIONAL PERFORMANCE ANALYSIS
# ==========================================

st.subheader("🌍 Regional Sales Performance")

col1, col2 = st.columns(2)

with col1:

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig9 = px.bar(
        region_sales,
        x="Region",
        y="Sales",
        color="Region",
        title="Region-wise Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig9,
        use_container_width=True
    )

with col2:

    city_sales = (
        filtered_df.groupby("City")["Sales"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    fig10 = px.bar(
        city_sales,
        x="Sales",
        y="City",
        orientation="h",
        title="Top 10 Cities by Sales",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig10,
        use_container_width=True
    )

# ==========================================
# 17. PROFITABILITY ANALYSIS
# ==========================================

st.subheader("📈 Profitability Analysis")

profit_category = (
    filtered_df.groupby("Category")[
        ["Sales", "Profit"]
    ].sum().reset_index()
)

fig11 = px.bar(
    profit_category,
    x="Category",
    y=["Sales", "Profit"],
    barmode="group",
    title="Category-wise Sales vs Profit",
    template="plotly_dark"
)

st.plotly_chart(
    fig11,
    use_container_width=True
)

# ==========================================
# 18. CUSTOMER ANALYSIS TABLE
# ==========================================

st.subheader("📋 Customer Segmentation Details")

customer_table = (
    segment_data[
        [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "RFM_Score",
            "Segment"
        ]
    ]
    .sort_values("RFM_Score", ascending=False)
)

st.dataframe(
    customer_table,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 19. PRODUCT PERFORMANCE TABLE
# ==========================================

st.subheader("🏆 Product Performance")

product_table = (
    filtered_df.groupby(
        ["ProductName", "Category"]
    )
    .agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum")
    )
    .reset_index()
    .sort_values("Total_Sales", ascending=False)
)

st.dataframe(
    product_table,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 20. BUSINESS INSIGHTS
# ==========================================

st.subheader("💡 Business Insights")

if not filtered_df.empty:

    best_category = (
        filtered_df.groupby("Category")["Sales"]
        .sum().idxmax()
    )

    best_region = (
        filtered_df.groupby("Region")["Sales"]
        .sum().idxmax()
    )

    best_product = (
        filtered_df.groupby("ProductName")["Sales"]
        .sum().idxmax()
    )

    most_profitable_category = (
        filtered_df.groupby("Category")["Profit"]
        .sum().idxmax()
    )

    st.success(
        f"🏆 Highest Revenue Category: {best_category}"
    )

    st.info(
        f"🌍 Best Performing Region: {best_region}"
    )

    st.info(
        f"📦 Top Selling Product: {best_product}"
    )

    st.success(
        f"💰 Most Profitable Category: "
        f"{most_profitable_category}"
    )

else:

    st.warning("No data available for selected filters.")

# ==========================================
# 21. DOWNLOAD DATA
# ==========================================

st.subheader("📥 Download Reports")

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Sales Data",
    data=csv,
    file_name="ecommerce_sales_report.csv",
    mime="text/csv"
)

# ==========================================
# 22. FOOTER
# ==========================================

st.divider()

st.markdown(
    "### 🛒 E-Commerce Sales & Customer Analytics"
)

st.caption(
    "Developed using Python, Pandas, NumPy, "
    "Plotly and Streamlit | Synthetic Dataset"
)

st.caption(
    "Project by Vidushi | Data Analytics Portfolio"
)
