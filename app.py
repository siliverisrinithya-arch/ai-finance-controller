import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Finance Controller",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("🤖 Autonomous AI Finance Controller")
st.markdown(
    "### Multi-Source Financial Analyzer & Intelligent Control System"
)

st.divider()

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.header("📂 Financial Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload your financial CSV file",
    type=["csv"]
)

# ---------------------------------------------------
# SAMPLE DATA
# ---------------------------------------------------

sample_data = pd.DataFrame({
    "Date": [
        "2026-08-01",
        "2026-08-02",
        "2026-08-03",
        "2026-08-04",
        "2026-08-05",
        "2026-08-06",
        "2026-08-07",
        "2026-08-08",
        "2026-08-09",
        "2026-08-10"
    ],
    "Type": [
        "Revenue",
        "Expense",
        "Expense",
        "Revenue",
        "Expense",
        "Revenue",
        "Expense",
        "Expense",
        "Revenue",
        "Expense"
    ],
    "Category": [
        "Sales",
        "Marketing",
        "Office",
        "Sales",
        "Travel",
        "Sales",
        "Marketing",
        "Technology",
        "Sales",
        "Operations"
    ],
    "Amount": [
        120000,
        15000,
        8000,
        95000,
        12000,
        135000,
        50000,
        18000,
        110000,
        10000
    ],
    "Vendor": [
        "Customer A",
        "Google Ads",
        "Office Supplies",
        "Customer B",
        "Travel Agency",
        "Customer C",
        "Meta Ads",
        "AWS",
        "Customer D",
        "Office Vendor"
    ]
})

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("Financial data uploaded successfully!")
else:
    df = sample_data
    st.info("Using sample financial data. Upload your own CSV from the sidebar.")

# ---------------------------------------------------
# DATA CLEANING
# ---------------------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

df["Amount"] = pd.to_numeric(
    df["Amount"],
    errors="coerce"
)

df = df.dropna(subset=["Amount"])

# ---------------------------------------------------
# FINANCIAL CALCULATIONS
# ---------------------------------------------------

revenue = df.loc[
    df["Type"].str.lower() == "revenue",
    "Amount"
].sum()

expenses = df.loc[
    df["Type"].str.lower() == "expense",
    "Amount"
].sum()

profit = revenue - expenses

if revenue > 0:
    profit_margin = (profit / revenue) * 100
else:
    profit_margin = 0

# ---------------------------------------------------
# KPI DASHBOARD
# ---------------------------------------------------

st.subheader("📊 Financial Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Revenue",
        f"₹{revenue:,.0f}"
    )

with col2:
    st.metric(
        "Total Expenses",
        f"₹{expenses:,.0f}"
    )

with col3:
    st.metric(
        "Net Profit",
        f"₹{profit:,.0f}"
    )

with col4:
    st.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%"
    )

st.divider()

# ---------------------------------------------------
# CHARTS
# ---------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("💰 Revenue vs Expenses")

    summary = pd.DataFrame({
        "Type": ["Revenue", "Expense"],
        "Amount": [revenue, expenses]
    })

    fig = px.bar(
        summary,
        x="Type",
        y="Amount",
        title="Revenue vs Expenses"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    st.subheader("📁 Expenses by Category")

    expense_data = df[
        df["Type"].str.lower() == "expense"
    ]

    category_summary = (
        expense_data
        .groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        category_summary,
        names="Category",
        values="Amount",
        title="Expense Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ---------------------------------------------------
# TRANSACTION DATA
# ---------------------------------------------------

st.subheader("📋 Transaction Records")

st.dataframe(
    df,
    use_container_width=True
)

# ---------------------------------------------------
# BASIC ANOMALY DETECTION
# ---------------------------------------------------

st.divider()

st.subheader("🚨 Financial Control Alerts")

alerts = []

# High expense detection
expense_data = df[
    df["Type"].str.lower() == "expense"
]

if not expense_data.empty:

    average_expense = expense_data["Amount"].mean()

    high_expenses = expense_data[
        expense_data["Amount"] > average_expense * 2
    ]

    for _, row in high_expenses.iterrows():

        alerts.append(
            f"⚠️ High expense detected: "
            f"₹{row['Amount']:,.0f} "
            f"for {row['Category']} "
            f"({row['Vendor']})"
        )

# Duplicate transaction detection
duplicates = df[
    df.duplicated(
        subset=["Date", "Type", "Category", "Amount", "Vendor"],
        keep=False
    )
]

if not duplicates.empty:

    alerts.append(
        f"⚠️ {len(duplicates)} potentially duplicate transactions detected."
    )

# Display alerts

if alerts:

    for alert in alerts:
        st.warning(alert)

else:

    st.success(
        "✅ No major financial control alerts detected."
    )

# ---------------------------------------------------
# BASIC AI CFO PLACEHOLDER
# ---------------------------------------------------

st.divider()

st.subheader("🤖 AI CFO Insights")

if profit > 0:

    st.success(
        f"Your business is currently profitable with "
        f"a net profit of ₹{profit:,.0f} "
        f"and a profit margin of {profit_margin:.2f}%."
    )

else:

    st.error(
        "The business is currently operating at a loss. "
        "Expense reduction should be reviewed."
    )

if expenses > revenue * 0.5:

    st.warning(
        "⚠️ Expenses represent more than 50% of revenue. "
        "Consider reviewing major expense categories."
    )

st.caption(
    "AI Finance Controller — MVP"
)