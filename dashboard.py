import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Set page configuration
st.set_page_config(page_title="Fraud Analysis Dashboard", page_icon="📊", layout="wide")

# Custom CSS for consistent theme
st.markdown("""
<style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
    }
    .metric-value {
        font-size: 24px;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-label {
        font-size: 14px;
        color: #555;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("synthetic_fraud_dataset.csv")
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.stop()

# Sidebar - Slicers and Filters
st.sidebar.header("Filters")
selected_country = st.sidebar.multiselect("Select Country", options=df["country"].unique(), default=df["country"].unique())
selected_type = st.sidebar.multiselect("Select Transaction Type", options=df["transaction_type"].unique(), default=df["transaction_type"].unique())
selected_merchant = st.sidebar.multiselect("Select Merchant Category", options=df["merchant_category"].unique(), default=df["merchant_category"].unique())

# Filter data
filtered_df = df[
    (df["country"].isin(selected_country)) &
    (df["transaction_type"].isin(selected_type)) &
    (df["merchant_category"].isin(selected_merchant))
]

# Main Dashboard
st.title("📊 Fraud Analysis Dashboard")
st.markdown("Interactive dashboard analyzing transaction data and fraud indicators.")

# KPIs
col1, col2, col3, col4 = st.columns(4)

total_transactions = len(filtered_df)
total_amount = filtered_df["amount"].sum()
fraud_cases = filtered_df["is_fraud"].sum()
fraud_rate = (fraud_cases / total_transactions * 100) if total_transactions > 0 else 0

with col1:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Transactions</div><div class="metric-value">{total_transactions:,}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Total Volume ($)</div><div class="metric-value">${total_amount:,.2f}</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Fraudulent Transactions</div><div class="metric-value">{fraud_cases:,}</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="metric-card"><div class="metric-label">Fraud Rate</div><div class="metric-value">{fraud_rate:.2f}%</div></div>', unsafe_allow_html=True)

st.write("---")

# Visualizations
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Time-Series: Transactions by Hour")
    hourly_data = filtered_df.groupby("hour")["amount"].sum().reset_index()
    fig_hourly = px.line(hourly_data, x="hour", y="amount", title="Total Transaction Volume by Hour of Day", markers=True, color_discrete_sequence=["#1f77b4"])
    fig_hourly.update_layout(xaxis_title="Hour of Day", yaxis_title="Total Amount")
    st.plotly_chart(fig_hourly, use_container_width=True)
    
    st.subheader("Fraud by Merchant Category")
    merchant_fraud = filtered_df[filtered_df["is_fraud"] == 1].groupby("merchant_category").size().reset_index(name="Fraud Count")
    fig_merchant = px.bar(merchant_fraud, x="merchant_category", y="Fraud Count", title="Fraud Cases per Merchant Category", color="merchant_category")
    st.plotly_chart(fig_merchant, use_container_width=True)

with col_right:
    st.subheader("Transaction Type Distribution")
    type_dist = filtered_df.groupby("transaction_type")["amount"].sum().reset_index()
    fig_type = px.pie(type_dist, values="amount", names="transaction_type", title="Transaction Volume by Type", hole=0.4)
    st.plotly_chart(fig_type, use_container_width=True)
    
    st.subheader("Risk Score Analysis")
    # Scatter plot of risk scores for a sample to avoid overplotting
    sample_df = filtered_df.sample(n=min(1000, len(filtered_df)), random_state=42)
    sample_df["Fraud Status"] = sample_df["is_fraud"].map({0: "Legitimate", 1: "Fraud"})
    fig_risk = px.scatter(sample_df, x="device_risk_score", y="ip_risk_score", color="Fraud Status", 
                          title="Device vs IP Risk Scores (Sampled)",
                          color_discrete_map={"Legitimate": "#2ca02c", "Fraud": "#d62728"}, opacity=0.7)
    st.plotly_chart(fig_risk, use_container_width=True)

# Data Table
st.write("---")
st.subheader("Recent Transactions")
st.dataframe(filtered_df.sort_values(by="amount", ascending=False).head(100), use_container_width=True)
