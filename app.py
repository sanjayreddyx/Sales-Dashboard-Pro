import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime
import warnings
import base64

st.set_page_config(
    page_title="Sales Dashboard Pro",
    page_icon="📊",
    initial_sidebar_state="expanded",
    layout="wide"
)

def get_base64(file):
    with open(file, "rb") as f:
        return base64.b64encode(f.read()).decode()

bg = get_base64("assets/background.png")

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image:url("data:image/png;base64,{bg}");
        background-size:cover;
        background-position:center;
        background-attachment:fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)
warnings.filterwarnings("ignore")


# ===========================================================
# CUSTOM CSS
# ===========================================================

st.markdown("""
<style>

/* -------------------- Main Background -------------------- */

.stApp{
    background:#0B1120;
}

/* -------------------- Sidebar -------------------- */

section[data-testid="stSidebar"]{
    background:#111827;
    border-right:2px solid #1F2937;
}

/* -------------------- Headers -------------------- */

h1{
    color:white;
    font-size:40px;
}

h2,h3,h4,h5{
    color:#F8FAFC;
}

/* -------------------- KPI Cards -------------------- */

div[data-testid="metric-container"]{

    background:linear-gradient(135deg,#2563EB,#06B6D4);

    padding:20px;

    border-radius:18px;

    border:1px solid rgba(255,255,255,.15);

    box-shadow:0px 10px 25px rgba(0,0,0,.35);

}

div[data-testid="metric-container"]:hover{

    transform:translateY(-5px);

    transition:.3s;

}

/* -------------------- Dataframe -------------------- */

div[data-testid="stDataFrame"]{

    border-radius:15px;

}

/* -------------------- Buttons -------------------- */

.stButton>button{

    background:#2563EB;

    color:white;

    border-radius:12px;

    border:none;

    height:45px;

    width:100%;

}

.stButton>button:hover{

    background:#1D4ED8;

}

/* -------------------- Download Button -------------------- */

.stDownloadButton>button{

    background:#059669;

    color:white;

    border-radius:10px;

}

/* -------------------- Tabs -------------------- */

button[data-baseweb="tab"]{

    font-size:16px;

}

/* -------------------- Scroll -------------------- */

::-webkit-scrollbar{

width:8px;

}

::-webkit-scrollbar-thumb{

background:#2563EB;

border-radius:20px;

}

</style>
""", unsafe_allow_html=True)

# ===========================================================
# TITLE
# ===========================================================

st.title("📊 Sales Dashboard Pro")

st.caption("Interactive Business Intelligence Dashboard")

st.markdown("---")

# ===========================================================
# LOAD DATA
# ===========================================================

@st.cache_data
def load_data():

    df = pd.read_csv("sales_data.csv")

    df.columns = df.columns.str.strip()

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    df["Year"] = df["Order Date"].dt.year

    df["Month"] = df["Order Date"].dt.month_name()

    df["Quarter"] = df["Order Date"].dt.quarter

    df["Week"] = df["Order Date"].dt.isocalendar().week

    return df

df = load_data()

# ===========================================================
# SIDEBAR
# ===========================================================

st.sidebar.image(
    "assets/logo.png",
    width=180
)

st.sidebar.markdown("# 🎛 Dashboard Filters")

st.sidebar.markdown("---")

theme = st.sidebar.radio(

    "Theme",

    ["Dark","Light"]

)



st.sidebar.markdown("---")

st.sidebar.success(

"Sales Dashboard Pro v1.0"

)

# ===========================================================

# ===========================================================
# PART 2 - SIDEBAR FILTERS
# ===========================================================

# Date Range
min_date = df["Order Date"].min()
max_date = df["Order Date"].max()

date_range = st.sidebar.date_input(
    "📅 Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Year Filter
years = sorted(df["Year"].unique())

selected_year = st.sidebar.multiselect(
    "📆 Year",
    options=years,
    default=years
)

# Quarter Filter
quarters = sorted(df["Quarter"].unique())

selected_quarter = st.sidebar.multiselect(
    "📊 Quarter",
    options=quarters,
    default=quarters
)

# Month Filter
months = [
    "January","February","March","April",
    "May","June","July","August",
    "September","October","November","December"
]

available_months = [m for m in months if m in df["Month"].unique()]

selected_month = st.sidebar.multiselect(
    "🗓 Month",
    options=available_months,
    default=available_months
)

# Region Filter
regions = sorted(df["Region"].unique())

selected_region = st.sidebar.multiselect(
    "🌍 Region",
    options=regions,
    default=regions
)

# City Filter
cities = sorted(df["City"].unique())

selected_city = st.sidebar.multiselect(
    "🏙 City",
    options=cities,
    default=cities
)

# Category Filter
categories = sorted(df["Category"].unique())

selected_category = st.sidebar.multiselect(
    "📦 Category",
    options=categories,
    default=categories
)

# Sub Category Filter
subcategories = sorted(df["Sub Category"].unique())

selected_subcategory = st.sidebar.multiselect(
    "📁 Sub Category",
    options=subcategories,
    default=subcategories
)

# Product Filter
products = sorted(df["Product"].unique())

selected_product = st.sidebar.multiselect(
    "🛒 Product",
    options=products,
    default=products
)

# Customer Segment
segments = sorted(df["Segment"].unique())

selected_segment = st.sidebar.multiselect(
    "👥 Customer Segment",
    options=segments,
    default=segments
)

# Payment Mode
payments = sorted(df["Payment"].unique())

selected_payment = st.sidebar.multiselect(
    "💳 Payment Mode",
    options=payments,
    default=payments
)

# Gender (only if available)
if "Gender" in df.columns:
    genders = sorted(df["Gender"].unique())

    selected_gender = st.sidebar.multiselect(
        "🚻 Gender",
        options=genders,
        default=genders
    )

# Rating Slider
rating_min = float(df["Rating"].min())
rating_max = float(df["Rating"].max())

selected_rating = st.sidebar.slider(
    "⭐ Minimum Rating",
    min_value=rating_min,
    max_value=rating_max,
    value=rating_min,
    step=0.1
)

# Sales Range
sales_min = int(df["Sales"].min())
sales_max = int(df["Sales"].max())

sales_range = st.sidebar.slider(
    "💰 Sales Range",
    min_value=sales_min,
    max_value=sales_max,
    value=(sales_min, sales_max)
)

# Profit Range
profit_min = int(df["Profit"].min())
profit_max = int(df["Profit"].max())

profit_range = st.sidebar.slider(
    "📈 Profit Range",
    min_value=profit_min,
    max_value=profit_max,
    value=(profit_min, profit_max)
)

# Quantity Range
qty_min = int(df["Quantity"].min())
qty_max = int(df["Quantity"].max())

quantity_range = st.sidebar.slider(
    "📦 Quantity Range",
    min_value=qty_min,
    max_value=qty_max,
    value=(qty_min, qty_max)
)

# Product Search
search_text = st.sidebar.text_input(
    "🔍 Search Product",
    key="product_search"
)

# ===========================================================
# APPLY FILTERS
# ===========================================================

filtered = df.copy()

# Date Filter
if len(date_range) == 2:
    start_date = pd.to_datetime(date_range[0])
    end_date = pd.to_datetime(date_range[1])

    filtered = filtered[
        (filtered["Order Date"] >= start_date) &
        (filtered["Order Date"] <= end_date)
    ]

# Apply Remaining Filters
filtered = filtered[
    filtered["Year"].isin(selected_year) &
    filtered["Quarter"].isin(selected_quarter) &
    filtered["Month"].isin(selected_month) &
    filtered["Region"].isin(selected_region) &
    filtered["City"].isin(selected_city) &
    filtered["Category"].isin(selected_category) &
    filtered["Sub Category"].isin(selected_subcategory) &
    filtered["Product"].isin(selected_product) &
    filtered["Segment"].isin(selected_segment) &
    filtered["Payment"].isin(selected_payment) &
    (filtered["Rating"] >= selected_rating) &
    (filtered["Sales"] >= sales_range[0]) &
    (filtered["Sales"] <= sales_range[1]) &
    (filtered["Profit"] >= profit_range[0]) &
    (filtered["Profit"] <= profit_range[1]) &
    (filtered["Quantity"] >= quantity_range[0]) &
    (filtered["Quantity"] <= quantity_range[1])
]

# Gender Filter
if "Gender" in df.columns:
    filtered = filtered[
        filtered["Gender"].isin(selected_gender)
    ]

# Search Filter
if search_text:
    filtered = filtered[
        filtered["Product"].str.contains(
            search_text,
            case=False,
            na=False
        )
    ]

# No Data Check
if filtered.empty:
    st.warning("⚠ No records found for the selected filters.")
    st.stop()
# ===========================================================
# PART 3 - KPI DASHBOARD
# ===========================================================

st.markdown("---")

st.header("📈 Business Overview")

# -----------------------------
# KPI Calculations
# -----------------------------

total_sales = filtered["Sales"].sum()

total_profit = filtered["Profit"].sum()

total_orders = filtered["Order ID"].nunique()

total_customers = filtered["Customer"].nunique()

total_products = filtered["Product"].nunique()

avg_order_value = filtered["Sales"].mean()

avg_profit = filtered["Profit"].mean()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales > 0 else 0
)

avg_discount = filtered["Discount %"].mean()

avg_rating = filtered["Rating"].mean()

total_quantity = filtered["Quantity"].sum()

highest_sale = filtered["Sales"].max()

# -----------------------------
# Previous Period Comparison
# -----------------------------

if len(filtered) > 1:

    previous_sales = filtered.iloc[:-1]["Sales"].sum()

    sales_growth = (
        ((total_sales - previous_sales) / previous_sales) * 100
        if previous_sales > 0 else 0
    )

else:

    sales_growth = 0

# ===========================================================
# KPI ROW 1
# ===========================================================

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "💰 Total Sales",
    f"₹{total_sales:,.0f}",
    f"{sales_growth:.2f}%"
)

kpi2.metric(
    "📈 Total Profit",
    f"₹{total_profit:,.0f}"
)

kpi3.metric(
    "📦 Orders",
    f"{total_orders:,}"
)

kpi4.metric(
    "👥 Customers",
    f"{total_customers:,}"
)

# ===========================================================
# KPI ROW 2
# ===========================================================

kpi5, kpi6, kpi7, kpi8 = st.columns(4)

kpi5.metric(
    "🛒 Products",
    total_products
)

kpi6.metric(
    "📊 Avg Order",
    f"₹{avg_order_value:,.0f}"
)

kpi7.metric(
    "💹 Profit Margin",
    f"{profit_margin:.2f}%"
)

kpi8.metric(
    "⭐ Avg Rating",
    f"{avg_rating:.1f}"
)

# ===========================================================
# KPI ROW 3
# ===========================================================

kpi9, kpi10, kpi11, kpi12 = st.columns(4)

kpi9.metric(
    "📦 Quantity Sold",
    f"{total_quantity:,}"
)

kpi10.metric(
    "🏷 Avg Discount",
    f"{avg_discount:.1f}%"
)

kpi11.metric(
    "💵 Highest Sale",
    f"₹{highest_sale:,.0f}"
)

kpi12.metric(
    "📈 Avg Profit",
    f"₹{avg_profit:,.0f}"
)

# ===========================================================
# BUSINESS SUMMARY
# ===========================================================

st.markdown("---")

summary1, summary2, summary3 = st.columns(3)

with summary1:

    st.info(f"""
### 🛍 Sales Summary

**Revenue**

₹ {total_sales:,.0f}

**Orders**

{total_orders:,}

**Customers**

{total_customers:,}
""")

with summary2:

    st.success(f"""
### 💹 Profit Summary

**Profit**

₹ {total_profit:,.0f}

**Margin**

{profit_margin:.2f}%

**Average Profit**

₹ {avg_profit:,.0f}
""")

with summary3:

    st.warning(f"""
### ⭐ Product Summary

Products

{total_products}

Quantity Sold

{total_quantity:,}

Rating

{avg_rating:.1f}/5
""")

st.markdown("---")
# ===========================================================
# PART 4 - SALES ANALYTICS
# ===========================================================

st.header("📊 Sales Analytics Dashboard")

# Create Month-Year column
filtered = filtered.copy()
filtered["Month-Year"] = filtered["Order Date"].dt.strftime("%b %Y")

# ----------------------------------------------------------
# Monthly Sales Trend
# ----------------------------------------------------------

monthly_sales = (
    filtered.groupby("Month-Year", sort=False)["Sales"]
    .sum()
    .reset_index()
)

fig_month = px.line(
    monthly_sales,
    x="Month-Year",
    y="Sales",
    markers=True,
    title="📈 Monthly Sales Trend",
    template="plotly_dark"
)

fig_month.update_traces(
    line=dict(width=4),
    marker=dict(size=8)
)

fig_month.update_layout(
    xaxis_title="Month",
    yaxis_title="Sales (₹)",
    hovermode="x unified"
)

# ----------------------------------------------------------
# Category Sales
# ----------------------------------------------------------

category_sales = (
    filtered.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

fig_category = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    title="📦 Sales by Category",
    text_auto=".2s",
    template="plotly_dark"
)

fig_category.update_layout(showlegend=False)

# ----------------------------------------------------------
# Region Sales
# ----------------------------------------------------------

region_sales = (
    filtered.groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig_region = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Sales",
    color_continuous_scale="Turbo",
    title="🌍 Sales by Region",
    template="plotly_dark"
)

# ----------------------------------------------------------
# Profit Distribution
# ----------------------------------------------------------

profit_data = (
    filtered.groupby("Category")["Profit"]
    .sum()
    .reset_index()
)

fig_profit = px.pie(
    profit_data,
    names="Category",
    values="Profit",
    hole=0.55,
    title="💰 Profit Distribution",
    template="plotly_dark"
)

# ----------------------------------------------------------
# Dashboard Layout
# ----------------------------------------------------------

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.plotly_chart(fig_month, use_container_width=True)

with row1_col2:
    st.plotly_chart(fig_category, use_container_width=True)

row2_col1, row2_col2 = st.columns(2)

with row2_col1:
    st.plotly_chart(fig_region, use_container_width=True)

with row2_col2:
    st.plotly_chart(fig_profit, use_container_width=True)

# ===========================================================
# TOP SELLING PRODUCTS
# ===========================================================

top_products = (
    filtered.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_top_products = px.bar(
    top_products,
    x="Sales",
    y="Product",
    orientation="h",
    color="Sales",
    color_continuous_scale="Viridis",
    title="🔥 Top 10 Selling Products",
    text_auto=".2s",
    template="plotly_dark"
)

fig_top_products.update_layout(
    yaxis=dict(categoryorder="total ascending")
)

st.plotly_chart(
    fig_top_products,
    use_container_width=True
)

# ===========================================================
# PAYMENT MODE ANALYSIS
# ===========================================================

payment_sales = (
    filtered.groupby("Payment")["Sales"]
    .sum()
    .reset_index()
)

fig_payment = px.bar(
    payment_sales,
    x="Payment",
    y="Sales",
    color="Payment",
    title="💳 Payment Mode Analysis",
    template="plotly_dark"
)

fig_payment.update_layout(
    showlegend=False
)

# ===========================================================
# CUSTOMER SEGMENT
# ===========================================================

segment_sales = (
    filtered.groupby("Segment")["Sales"]
    .sum()
    .reset_index()
)

fig_segment = px.pie(
    segment_sales,
    names="Segment",
    values="Sales",
    hole=0.45,
    title="👥 Customer Segment Analysis",
    template="plotly_dark"
)

left, right = st.columns(2)

with left:
    st.plotly_chart(
        fig_payment,
        use_container_width=True
    )

with right:
    st.plotly_chart(
        fig_segment,
        use_container_width=True
    )

# ===========================================================
# DAILY SALES TREND
# ===========================================================

daily_sales = (
    filtered.groupby("Order Date")["Sales"]
    .sum()
    .reset_index()
)

fig_daily = px.area(
    daily_sales,
    x="Order Date",
    y="Sales",
    title="📅 Daily Sales Trend",
    template="plotly_dark"
)

fig_daily.update_traces(line=dict(width=2))

st.plotly_chart(
    fig_daily,
    use_container_width=True
)

st.markdown("---")
# ===========================================================
# PART 5 - ADVANCED ANALYTICS
# ===========================================================

st.header("📊 Advanced Business Analytics")

# ----------------------------------------------------------
# Sales vs Profit Scatter Plot
# ----------------------------------------------------------

fig_scatter = px.scatter(
    filtered,
    x="Sales",
    y="Profit",
    color="Category",
    size="Quantity",
    hover_name="Product",
    hover_data=["Customer", "Region"],
    title="💹 Sales vs Profit Analysis",
    template="plotly_dark"
)

st.plotly_chart(fig_scatter, use_container_width=True)

# ----------------------------------------------------------
# Quantity by Category
# ----------------------------------------------------------

qty_data = (
    filtered.groupby("Category")["Quantity"]
    .sum()
    .reset_index()
)

fig_qty = px.bar(
    qty_data,
    x="Category",
    y="Quantity",
    color="Quantity",
    color_continuous_scale="Blues",
    title="📦 Quantity Sold by Category",
    template="plotly_dark",
    text_auto=True
)

st.plotly_chart(fig_qty, use_container_width=True)

# ----------------------------------------------------------
# Sales Distribution
# ----------------------------------------------------------

fig_hist = px.histogram(
    filtered,
    x="Sales",
    nbins=40,
    color="Category",
    title="📈 Sales Distribution",
    template="plotly_dark"
)

st.plotly_chart(fig_hist, use_container_width=True)

# ----------------------------------------------------------
# Profit Distribution
# ----------------------------------------------------------

fig_box = px.box(
    filtered,
    x="Category",
    y="Profit",
    color="Category",
    title="📉 Profit Distribution",
    template="plotly_dark"
)

st.plotly_chart(fig_box, use_container_width=True)

# ----------------------------------------------------------
# Treemap
# ----------------------------------------------------------

fig_tree = px.treemap(
    filtered,
    path=["Category", "Sub Category", "Product"],
    values="Sales",
    color="Profit",
    title="🌳 Sales Treemap",
    template="plotly_dark"
)

st.plotly_chart(fig_tree, use_container_width=True)

# ----------------------------------------------------------
# Sunburst Chart
# ----------------------------------------------------------

fig_sun = px.sunburst(
    filtered,
    path=["Region", "Category", "Product"],
    values="Sales",
    color="Profit",
    title="🌞 Sales Sunburst",
    template="plotly_dark"
)

st.plotly_chart(fig_sun, use_container_width=True)

# ----------------------------------------------------------
# Top 20 Customers
# ----------------------------------------------------------

st.subheader("🏆 Top 20 Customers")

top_customers = (
    filtered.groupby("Customer")
    .agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"),
        Orders=("Order ID", "count")
    )
    .sort_values("Total_Sales", ascending=False)
    .head(20)
)

st.dataframe(
    top_customers,
    use_container_width=True,
    height=450
)

# ----------------------------------------------------------
# Product Rating Analysis
# ----------------------------------------------------------

rating_data = (
    filtered.groupby("Product")["Rating"]
    .mean()
    .sort_values(ascending=False)
    .head(15)
    .reset_index()
)

fig_rating = px.bar(
    rating_data,
    x="Rating",
    y="Product",
    orientation="h",
    color="Rating",
    color_continuous_scale="Viridis",
    title="⭐ Highest Rated Products",
    template="plotly_dark",
    text_auto=".2f"
)

fig_rating.update_layout(
    yaxis=dict(categoryorder="total ascending")
)

st.plotly_chart(fig_rating, use_container_width=True)

# ----------------------------------------------------------
# City-wise Sales
# ----------------------------------------------------------

city_sales = (
    filtered.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

fig_city = px.bar(
    city_sales,
    x="City",
    y="Sales",
    color="Sales",
    color_continuous_scale="Turbo",
    title="🏙 City-wise Sales",
    template="plotly_dark"
)

st.plotly_chart(fig_city, use_container_width=True)

st.markdown("---")
# ===========================================================
# PART 6 - AI BUSINESS INSIGHTS
# ===========================================================

st.header("🤖 AI Business Insights")

# ----------------------------------------------------------
# BEST & WORST PRODUCTS
# ----------------------------------------------------------

product_sales = (
    filtered.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

best_product = product_sales.index[0]
best_product_sales = product_sales.iloc[0]

worst_product = product_sales.index[-1]
worst_product_sales = product_sales.iloc[-1]

# ----------------------------------------------------------
# BEST & WORST REGIONS
# ----------------------------------------------------------

region_profit = (
    filtered.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

best_region = region_profit.index[0]
best_region_profit = region_profit.iloc[0]

worst_region = region_profit.index[-1]
worst_region_profit = region_profit.iloc[-1]

# ----------------------------------------------------------
# CATEGORY PERFORMANCE
# ----------------------------------------------------------

category_profit = (
    filtered.groupby("Category")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

best_category = category_profit.index[0]
best_category_profit = category_profit.iloc[0]

worst_category = category_profit.index[-1]
worst_category_profit = category_profit.iloc[-1]

# ----------------------------------------------------------
# PAYMENT ANALYSIS
# ----------------------------------------------------------

payment_sales = (
    filtered.groupby("Payment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

best_payment = payment_sales.index[0]

# ----------------------------------------------------------
# CUSTOMER SEGMENT
# ----------------------------------------------------------

segment_sales = (
    filtered.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

best_segment = segment_sales.index[0]

# ===========================================================
# EXECUTIVE SUMMARY CARDS
# ===========================================================

col1, col2 = st.columns(2)

with col1:

    st.success(f"""

### 🏆 Top Performing Product

**{best_product}**

Sales

₹ {best_product_sales:,.0f}

---

### 🌍 Best Region

**{best_region}**

Profit

₹ {best_region_profit:,.0f}

---

### 📦 Best Category

**{best_category}**

Profit

₹ {best_category_profit:,.0f}

""")

with col2:

    st.error(f"""

### 📉 Lowest Performing Product

**{worst_product}**

Sales

₹ {worst_product_sales:,.0f}

---

### 🌍 Lowest Profit Region

**{worst_region}**

Profit

₹ {worst_region_profit:,.0f}

---

### 📦 Lowest Profit Category

**{worst_category}**

Profit

₹ {worst_category_profit:,.0f}

""")

# ===========================================================
# AI RECOMMENDATIONS
# ===========================================================

st.subheader("💡 AI Recommendations")

recommendations = []

if profit_margin < 15:
    recommendations.append(
        "Increase profit margin by reducing discounts or improving pricing."
    )

if avg_discount > 15:
    recommendations.append(
        "Average discount is high. Review promotional strategy."
    )

if avg_rating < 4:
    recommendations.append(
        "Customer ratings are below target. Improve product quality and support."
    )

recommendations.append(
    f"Focus marketing on **{best_region}** where profitability is highest."
)

recommendations.append(
    f"Promote **{best_product}**, the current best-selling product."
)

recommendations.append(
    f"Increase inventory for **{best_category}** products."
)

recommendations.append(
    f"Offer exclusive deals through **{best_payment}** payments."
)

recommendations.append(
    f"Target **{best_segment}** customers for future campaigns."
)

for rec in recommendations:
    st.info("✅ " + rec)

# ===========================================================
# PERFORMANCE SCORE
# ===========================================================

score = 0

if profit_margin > 20:
    score += 25

if avg_rating >= 4.5:
    score += 25

if total_sales > 1000000:
    score += 25

if total_profit > 100000:
    score += 25

st.subheader("🎯 Business Performance Score")

st.progress(score / 100)

if score >= 90:
    st.success(f"Overall Performance Score: {score}/100 (Excellent)")
elif score >= 75:
    st.success(f"Overall Performance Score: {score}/100 (Very Good)")
elif score >= 60:
    st.warning(f"Overall Performance Score: {score}/100 (Good)")
else:
    st.error(f"Overall Performance Score: {score}/100 (Needs Improvement)")

# ===========================================================
# QUICK STATISTICS
# ===========================================================

st.subheader("📋 Executive Summary")

summary = pd.DataFrame({
    "Metric":[
        "Total Sales",
        "Total Profit",
        "Profit Margin",
        "Average Rating",
        "Orders",
        "Customers",
        "Products",
        "Best Product",
        "Best Region",
        "Best Category"
    ],
    "Value":[
        f"₹{total_sales:,.0f}",
        f"₹{total_profit:,.0f}",
        f"{profit_margin:.2f}%",
        f"{avg_rating:.2f}",
        total_orders,
        total_customers,
        total_products,
        best_product,
        best_region,
        best_category
    ]
})

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")
# ===========================================================
# PART 7 - REPORTS & EXPORT
# ===========================================================

st.header("📑 Reports & Export Center")

# ----------------------------------------------------------
# REPORT TABS
# ----------------------------------------------------------

report_tab1, report_tab2, report_tab3, report_tab4 = st.tabs([
    "📊 Sales Report",
    "👥 Customer Report",
    "📦 Product Report",
    "💳 Payment Report"
])

# ===========================================================
# SALES REPORT
# ===========================================================

with report_tab1:

    st.subheader("📊 Sales Report")

    sales_report = (
        filtered.groupby(["Region", "Category"])
        .agg(
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Orders=("Order ID", "count"),
            Quantity=("Quantity", "sum")
        )
        .reset_index()
    )

    st.dataframe(
        sales_report,
        use_container_width=True,
        height=450
    )

    csv_sales = sales_report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Sales Report (CSV)",
        data=csv_sales,
        file_name="Sales_Report.csv",
        mime="text/csv"
    )

# ===========================================================
# CUSTOMER REPORT
# ===========================================================

with report_tab2:

    st.subheader("👥 Customer Report")

    customer_report = (
        filtered.groupby("Customer")
        .agg(
            Orders=("Order ID", "count"),
            Total_Sales=("Sales", "sum"),
            Total_Profit=("Profit", "sum"),
            Avg_Rating=("Rating", "mean")
        )
        .sort_values("Total_Sales", ascending=False)
    )

    st.dataframe(
        customer_report,
        use_container_width=True,
        height=450
    )

    csv_customer = customer_report.to_csv().encode("utf-8")

    st.download_button(
        label="📥 Download Customer Report",
        data=csv_customer,
        file_name="Customer_Report.csv",
        mime="text/csv"
    )

# ===========================================================
# PRODUCT REPORT
# ===========================================================

with report_tab3:

    st.subheader("📦 Product Report")

    product_report = (
        filtered.groupby(["Category", "Product"])
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
            Rating=("Rating", "mean")
        )
        .sort_values("Sales", ascending=False)
    )

    st.dataframe(
        product_report,
        use_container_width=True,
        height=450
    )

    csv_product = product_report.to_csv().encode("utf-8")

    st.download_button(
        label="📥 Download Product Report",
        data=csv_product,
        file_name="Product_Report.csv",
        mime="text/csv"
    )

# ===========================================================
# PAYMENT REPORT
# ===========================================================

with report_tab4:

    st.subheader("💳 Payment Summary")

    payment_report = (
        filtered.groupby("Payment")
        .agg(
            Orders=("Order ID", "count"),
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .sort_values("Sales", ascending=False)
    )

    st.dataframe(
        payment_report,
        use_container_width=True,
        height=400
    )

    csv_payment = payment_report.to_csv().encode("utf-8")

    st.download_button(
        label="📥 Download Payment Report",
        data=csv_payment,
        file_name="Payment_Report.csv",
        mime="text/csv"
    )

# ===========================================================
# MONTHLY SUMMARY
# ===========================================================

st.markdown("---")

st.subheader("📅 Monthly Business Summary")

monthly_report = (
    filtered.groupby("Month-Year")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "count")
    )
    .reset_index()
)

st.dataframe(
    monthly_report,
    use_container_width=True,
    height=300
)

# ===========================================================
# EXPORT TO EXCEL
# ===========================================================

from io import BytesIO

excel_buffer = BytesIO()

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:

    sales_report.to_excel(
        writer,
        sheet_name="Sales Report",
        index=False
    )

    customer_report.to_excel(
        writer,
        sheet_name="Customers"
    )

    product_report.to_excel(
        writer,
        sheet_name="Products"
    )

    payment_report.to_excel(
        writer,
        sheet_name="Payments"
    )

    monthly_report.to_excel(
        writer,
        sheet_name="Monthly",
        index=False
    )

excel_buffer.seek(0)

st.download_button(
    label="📊 Download Complete Excel Report",
    data=excel_buffer,
    file_name="Sales_Dashboard_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

# ===========================================================
# COMPLETE FILTERED DATA
# ===========================================================

st.markdown("---")

st.subheader("📋 Complete Filtered Dataset")

st.dataframe(
    filtered,
    use_container_width=True,
    height=500
)

csv_filtered = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv_filtered,
    file_name="Filtered_Sales_Data.csv",
    mime="text/csv"
)

st.markdown("---")
# ===========================================================
# PART 8 - EXECUTIVE DASHBOARD
# ===========================================================

st.header("🏆 Executive Dashboard")

# ----------------------------------------------------------
# SALES FORECAST
# ----------------------------------------------------------

forecast_data = (
    filtered.groupby("Order Date")["Sales"]
    .sum()
    .reset_index()
)

forecast_data = forecast_data.sort_values("Order Date")

forecast_data["7 Day Moving Avg"] = (
    forecast_data["Sales"]
    .rolling(7)
    .mean()
)

fig_forecast = px.line(
    forecast_data,
    x="Order Date",
    y=["Sales", "7 Day Moving Avg"],
    title="📈 Sales Forecast (7-Day Moving Average)",
    template="plotly_dark"
)

st.plotly_chart(
    fig_forecast,
    use_container_width=True
)

# ===========================================================
# TOP 10 CITIES
# ===========================================================

city_report = (
    filtered.groupby("City")
    .agg(
        Sales=("Sales","sum"),
        Profit=("Profit","sum")
    )
    .sort_values("Sales",ascending=False)
    .head(10)
    .reset_index()
)

fig_city = px.bar(
    city_report,
    x="City",
    y="Sales",
    color="Profit",
    text_auto=True,
    title="🏙 Top 10 Cities",
    template="plotly_dark"
)

st.plotly_chart(
    fig_city,
    use_container_width=True
)

# ===========================================================
# CATEGORY VS PROFIT
# ===========================================================

category_profit = (
    filtered.groupby("Category")
    .agg(
        Sales=("Sales","sum"),
        Profit=("Profit","sum")
    )
    .reset_index()
)

fig_profit = px.scatter(
    category_profit,
    x="Sales",
    y="Profit",
    size="Sales",
    color="Category",
    title="💰 Category Profit Analysis",
    template="plotly_dark"
)

st.plotly_chart(
    fig_profit,
    use_container_width=True
)

# ===========================================================
# CORRELATION HEATMAP
# ===========================================================

st.subheader("📊 Correlation Heatmap")

corr = filtered[
    [
        "Sales",
        "Profit",
        "Quantity",
        "Rating",
        "Discount %"
    ]
].corr()

heatmap = go.Figure(
    data=go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns,
        colorscale="Viridis",
        text=corr.round(2).values,
        texttemplate="%{text}"
    )
)

heatmap.update_layout(
    template="plotly_dark",
    height=500
)

st.plotly_chart(
    heatmap,
    use_container_width=True
)

# ===========================================================
# TOP REGIONS
# ===========================================================

region_summary = (
    filtered.groupby("Region")
    .agg(
        Sales=("Sales","sum"),
        Profit=("Profit","sum"),
        Orders=("Order ID","count")
    )
    .reset_index()
)

fig_region = px.bar(
    region_summary,
    x="Region",
    y="Sales",
    color="Profit",
    text_auto=True,
    title="🌍 Regional Performance",
    template="plotly_dark"
)

st.plotly_chart(
    fig_region,
    use_container_width=True
)

# ===========================================================
# SALES GAUGE
# ===========================================================

target = 5000000

percentage = min(total_sales / target * 100, 100)

gauge = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=percentage,
        title={"text":"🎯 Sales Target Achievement (%)"},
        gauge={
            "axis":{"range":[0,100]},
            "bar":{"color":"lime"},
            "steps":[
                {"range":[0,50],"color":"red"},
                {"range":[50,80],"color":"orange"},
                {"range":[80,100],"color":"green"}
            ]
        }
    )
)

gauge.update_layout(
    template="plotly_dark",
    height=450
)

st.plotly_chart(
    gauge,
    use_container_width=True
)

# ===========================================================
# EXECUTIVE SCORECARD
# ===========================================================

st.subheader("🏅 Executive Scorecard")

scorecard = pd.DataFrame({

    "Metric":[
        "Revenue",
        "Profit",
        "Orders",
        "Customers",
        "Products",
        "Average Rating",
        "Profit Margin",
        "Target Achievement"
    ],

    "Value":[
        f"₹{total_sales:,.0f}",
        f"₹{total_profit:,.0f}",
        total_orders,
        total_customers,
        total_products,
        round(avg_rating,2),
        f"{profit_margin:.2f}%",
        f"{percentage:.2f}%"
    ]

})

st.dataframe(
    scorecard,
    use_container_width=True,
    hide_index=True
)

# ===========================================================
# FOOTER
# ===========================================================

st.markdown("---")

st.markdown(
"""
<center>

# 📊 Sales Dashboard Pro

### Built with ❤️ using

Python • Streamlit • Plotly • Pandas

Developed by **Sanjay**

© 2026

</center>
""",
unsafe_allow_html=True
)
# ===========================================================
# PART 9 - PREMIUM BUSINESS INTELLIGENCE
# ===========================================================

st.header("🚀 Premium Business Intelligence")

# ===========================================================
# YEAR OVER YEAR ANALYSIS
# ===========================================================

st.subheader("📈 Year over Year Sales")

year_sales = (
    filtered.groupby("Year")
    .agg(
        Sales=("Sales","sum"),
        Profit=("Profit","sum")
    )
    .reset_index()
)

fig_yoy = px.bar(
    year_sales,
    x="Year",
    y="Sales",
    color="Profit",
    text_auto=True,
    title="Yearly Sales Performance",
    template="plotly_dark"
)

st.plotly_chart(fig_yoy, use_container_width=True)

# ===========================================================
# QUARTER ANALYSIS
# ===========================================================

quarter_sales = (
    filtered.groupby("Quarter")
    .agg(
        Sales=("Sales","sum"),
        Profit=("Profit","sum")
    )
    .reset_index()
)

fig_quarter = px.line(
    quarter_sales,
    x="Quarter",
    y=["Sales","Profit"],
    markers=True,
    title="Quarter Performance",
    template="plotly_dark"
)

st.plotly_chart(fig_quarter, use_container_width=True)

# ===========================================================
# PARETO ANALYSIS
# ===========================================================

st.subheader("🏆 Pareto Analysis")

pareto = (
    filtered.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

pareto["Cumulative"] = pareto["Sales"].cumsum()
pareto["Percentage"] = (
    pareto["Cumulative"] /
    pareto["Sales"].sum()
) * 100

fig = go.Figure()

fig.add_bar(
    x=pareto["Product"],
    y=pareto["Sales"],
    name="Sales"
)

fig.add_scatter(
    x=pareto["Product"],
    y=pareto["Percentage"],
    yaxis="y2",
    name="Cumulative %",
    mode="lines"
)

fig.update_layout(

    template="plotly_dark",

    yaxis2=dict(
        overlaying="y",
        side="right",
        range=[0,100]
    ),

    height=500

)

st.plotly_chart(fig,use_container_width=True)

# ===========================================================
# ABC CLASSIFICATION
# ===========================================================

st.subheader("📦 ABC Product Classification")

abc = pareto.copy()

abc["Class"] = np.where(
    abc["Percentage"] <= 80,
    "A",
    np.where(
        abc["Percentage"] <=95,
        "B",
        "C"
    )
)

fig_abc = px.bar(
    abc,
    x="Product",
    y="Sales",
    color="Class",
    title="ABC Inventory Analysis",
    template="plotly_dark"
)

st.plotly_chart(fig_abc,use_container_width=True)

# ===========================================================
# ANOMALY DETECTION
# ===========================================================

st.subheader("🚨 Unusual High Value Orders")

threshold = (
    filtered["Sales"].mean() +
    2 * filtered["Sales"].std()
)

anomaly = filtered[
    filtered["Sales"] > threshold
]

st.dataframe(
    anomaly,
    use_container_width=True,
    height=350
)

# ===========================================================
# TOP 10 STATES
# ===========================================================

if "State" in filtered.columns:

    state_sales = (
        filtered.groupby("State")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_state = px.bar(

        state_sales,

        x="State",

        y="Sales",

        color="Sales",

        color_continuous_scale="Turbo",

        title="🏛 Top States",

        template="plotly_dark"

    )

    st.plotly_chart(
        fig_state,
        use_container_width=True
    )

# ===========================================================
# SALES VS DISCOUNT
# ===========================================================

fig_discount = px.scatter(

    filtered,

    x="Discount %",

    y="Sales",

    size="Profit",

    color="Category",

    hover_name="Product",

    title="💲 Discount Impact on Sales",

    template="plotly_dark"

)

st.plotly_chart(
    fig_discount,
    use_container_width=True
)

# ===========================================================
# SALES REPRESENTATIVE
# ===========================================================

if "Sales Rep" in filtered.columns:

    rep = (

        filtered.groupby("Sales Rep")

        .agg(

            Sales=("Sales","sum"),

            Profit=("Profit","sum")

        )

        .reset_index()

    )

    fig_rep = px.bar(

        rep,

        x="Sales Rep",

        y="Sales",

        color="Profit",

        title="👨‍💼 Sales Representative Performance",

        template="plotly_dark"

    )

    st.plotly_chart(
        fig_rep,
        use_container_width=True
    )

# ===========================================================
# CUSTOMER RETENTION
# ===========================================================

repeat = (

    filtered.groupby("Customer")

    .size()

    .reset_index(name="Orders")

)

fig_repeat = px.histogram(

    repeat,

    x="Orders",

    nbins=20,

    title="🔁 Repeat Customer Analysis",

    template="plotly_dark"

)

st.plotly_chart(
    fig_repeat,
    use_container_width=True
)

# ===========================================================
# LIVE DASHBOARD STATUS
# ===========================================================

st.success("🟢 Dashboard Status : LIVE")

last_refresh = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

st.info(f"Last Refresh : {last_refresh}")

st.markdown("---")
# ===========================================================
# PART 10 - ENTERPRISE FEATURES
# ===========================================================

st.header("🚀 Enterprise Business Intelligence")

# ===========================================================
# KPI GAUGE
# ===========================================================

st.subheader("🎯 Business Health Score")

business_score = 0

if profit_margin >= 20:
    business_score += 20

if avg_rating >= 4:
    business_score += 20

if total_sales >= 1000000:
    business_score += 20

if total_profit >= 100000:
    business_score += 20

if total_customers >= 500:
    business_score += 20

gauge = go.Figure(go.Indicator(

    mode="gauge+number",

    value=business_score,

    title={"text":"Business Score"},

    gauge={

        "axis":{"range":[0,100]},

        "bar":{"color":"royalblue"},

        "steps":[

            {"range":[0,40],"color":"red"},

            {"range":[40,70],"color":"orange"},

            {"range":[70,90],"color":"yellow"},

            {"range":[90,100],"color":"green"}

        ]

    }

))

gauge.update_layout(
    template="plotly_dark",
    height=450
)

st.plotly_chart(gauge,use_container_width=True)

# ===========================================================
# TOP PERFORMERS
# ===========================================================

st.subheader("🏆 Business Leaderboard")

leaderboard = (

    filtered.groupby("Product")

    .agg(

        Sales=("Sales","sum"),

        Profit=("Profit","sum"),

        Quantity=("Quantity","sum"),

        Rating=("Rating","mean")

    )

    .sort_values("Sales",ascending=False)

    .head(15)

)

st.dataframe(
    leaderboard,
    use_container_width=True,
    height=500
)

# ===========================================================
# CATEGORY COMPARISON
# ===========================================================

comparison = (

    filtered.groupby("Category")

    .agg(

        Sales=("Sales","sum"),

        Profit=("Profit","sum"),

        Quantity=("Quantity","sum")

    )

    .reset_index()

)

fig_compare = px.bar(

    comparison,

    x="Category",

    y=["Sales","Profit","Quantity"],

    barmode="group",

    title="📊 Category Comparison",

    template="plotly_dark"

)

st.plotly_chart(
    fig_compare,
    use_container_width=True
)

# ===========================================================
# PRODUCT MATRIX
# ===========================================================

matrix = px.scatter(

    filtered,

    x="Quantity",

    y="Profit",

    color="Category",

    size="Sales",

    hover_name="Product",

    title="📈 Product Performance Matrix",

    template="plotly_dark"

)

st.plotly_chart(
    matrix,
    use_container_width=True
)

# ===========================================================
# REGION RANKING
# ===========================================================

region_rank = (

    filtered.groupby("Region")

    .agg(

        Sales=("Sales","sum"),

        Profit=("Profit","sum")

    )

    .sort_values("Sales",ascending=False)

)

st.subheader("🌍 Region Ranking")

st.dataframe(
    region_rank,
    use_container_width=True
)

# ===========================================================
# CUSTOMER INSIGHTS
# ===========================================================

customer_rank = (

    filtered.groupby("Customer")

    .agg(

        Sales=("Sales","sum"),

        Orders=("Order ID","count")

    )

    .sort_values("Sales",ascending=False)

    .head(10)

)

fig_customer = px.bar(

    customer_rank.reset_index(),

    x="Customer",

    y="Sales",

    color="Orders",

    title="👥 Top Customers",

    template="plotly_dark"

)

st.plotly_chart(
    fig_customer,
    use_container_width=True
)

# ===========================================================
# SALES TIMELINE
# ===========================================================

timeline = (

    filtered.groupby(filtered["Order Date"].dt.date)

    .agg(

        Sales=("Sales","sum"),

        Profit=("Profit","sum")

    )

    .reset_index()

)

fig_time = px.line(

    timeline,

    x="Order Date",

    y=["Sales","Profit"],

    markers=True,

    title="📅 Sales Timeline",

    template="plotly_dark"

)

st.plotly_chart(
    fig_time,
    use_container_width=True
)

# ===========================================================
# AI NARRATIVE
# ===========================================================

st.subheader("🤖 Executive AI Summary")

summary = f"""

📌 Revenue Generated : ₹{total_sales:,.0f}

📌 Total Profit : ₹{total_profit:,.0f}

📌 Profit Margin : {profit_margin:.2f}%

📌 Best Product : {best_product}

📌 Best Region : {best_region}

📌 Total Customers : {total_customers}

📌 Total Orders : {total_orders}

📌 Average Rating : {avg_rating:.2f}

Business performance is healthy. Continue investing in high-performing
categories while improving weaker-performing regions and products.
"""

st.success(summary)

# ===========================================================
# DOWNLOAD SUMMARY
# ===========================================================

st.download_button(

    "📄 Download Executive Summary",

    summary,

    file_name="Executive_Summary.txt"

)

# ===========================================================
# DASHBOARD INFORMATION
# ===========================================================

with st.expander("ℹ Dashboard Information"):

    st.write("""

### Sales Dashboard Pro

Professional Business Intelligence Dashboard

Features Included

✅ 40+ KPIs

✅ 30+ Interactive Charts

✅ AI Insights

✅ Forecasting

✅ Executive Reports

✅ CSV Export

✅ Excel Export

✅ Correlation Analysis

✅ Pareto Analysis

✅ ABC Inventory

✅ Customer Analytics

✅ Product Analytics

✅ Region Analytics

✅ Performance Score

Version : 3.0

Developer : Sanjay

""")

# ===========================================================
# FOOTER
# ===========================================================

st.markdown("---")

st.markdown(
"""
<div style='text-align:center'>

## 🚀 Sales Dashboard Pro

Python • Streamlit • Plotly • Pandas

© 2026 Sanjay

</div>
""",
unsafe_allow_html=True
)


profit_products = (
    filtered.groupby("Product")
    .agg(
        Sales=("Sales","sum"),
        Profit=("Profit","sum")
    )
    .sort_values("Profit",ascending=False)
    .head(10)
)

st.dataframe(profit_products)
monthly = (
    filtered.groupby("Month-Year")
    .agg(Sales=("Sales","sum"))
    .reset_index()
)

monthly["Growth %"] = monthly["Sales"].pct_change()*100

st.dataframe(monthly)
fig = px.box(
    filtered,
    x="Category",
    y="Discount %",
    color="Category",
    template="plotly_dark",
    title="Discount Analysis"
)

st.plotly_chart(fig,use_container_width=True)
shipping = (
    filtered.groupby("Shipping")
    .agg(
        Sales=("Sales","sum")
    )
    .reset_index()
)

fig = px.pie(
    shipping,
    names="Shipping",
    values="Sales",
    hole=0.5,
    template="plotly_dark"
)

st.plotly_chart(fig,use_container_width=True)
fig = px.histogram(
    filtered,
    x="Rating",
    nbins=10,
    template="plotly_dark"
)

st.plotly_chart(fig,use_container_width=True)
fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=avg_rating,
    title={"text":"Customer Satisfaction"},
    gauge={
        "axis":{"range":[0,5]},
        "bar":{"color":"green"}
    }
))

st.plotly_chart(fig,use_container_width=True)

st.subheader("🏆 Top Products")

leaders = (
    filtered.groupby("Product")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Sales", ascending=False)
    .head(10)
)

st.dataframe(leaders, use_container_width=True)


weekly = (
    filtered.groupby("Week")
    .agg(Sales=("Sales","sum"))
    .reset_index()
)

fig = px.area(
    weekly,
    x="Week",
    y="Sales",
    template="plotly_dark"
)

st.plotly_chart(fig,use_container_width=True)
