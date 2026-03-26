import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# 1. Database Connection Logic
# ---------------------------------------------------------
def get_data(query):
    conn = sqlite3.connect("phonepe_pulse.db")
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# ---------------------------------------------------------
# 2. Page Setup & Styling [cite: 39]
# ---------------------------------------------------------
st.set_page_config(page_title="PhonePe Pulse Dashboard", layout="wide")
st.title("💸 PhonePe Transaction & User Insights")
st.markdown("---")

# ---------------------------------------------------------
# 3. Sidebar Filters
# ---------------------------------------------------------
st.sidebar.header("Explore Data")
states = get_data("SELECT DISTINCT State FROM aggregated_transaction")["State"].tolist()
years = get_data("SELECT DISTINCT Year FROM aggregated_transaction")["Year"].tolist()

selected_state = st.sidebar.selectbox("Select State", states)
selected_year = st.sidebar.selectbox("Select Year", years)
selected_quarter = st.sidebar.slider("Select Quarter", 1, 4, 1)

# ---------------------------------------------------------
# 4. Main Dashboard Metrics (Business KPIs) [cite: 4-15]
# ---------------------------------------------------------
st.header(f"Insights for {selected_state.title()} ({selected_year} - Q{selected_quarter})")

col1, col2, col3 = st.columns(3)

# Payment Performance Metric
query_total = f"""
    SELECT SUM(Transaction_amount) as Total_Amt, SUM(Transaction_count) as Total_Count 
    FROM aggregated_transaction 
    WHERE State='{selected_state}' AND Year={selected_year} AND Quarter={selected_quarter}
"""
totals = get_data(query_total)
col1.metric("Total Transaction Value", f"₹{totals['Total_Amt'][0]:,.0f}")
col2.metric("Total Transaction Count", f"{totals['Total_Count'][0]:,.0f}")

# User Engagement Metric
query_users = f"""
    SELECT Registered_Users FROM aggregated_user 
    WHERE State='{selected_state}' AND Year={selected_year} AND Quarter={selected_quarter}
"""
user_count = get_data(query_users)
if not user_count.empty:
    col3.metric("Registered Users", f"{user_count['Registered_Users'][0]:,.0f}")

st.markdown("---")

# ---------------------------------------------------------
# 5. Visualizations [cite: 38, 40]
# ---------------------------------------------------------
viz_col1, viz_col2 = st.columns(2)

with viz_col1:
    # Payment Performance: Category breakdown [cite: 9]
    st.subheader("Payment Performance by Category")
    q_cat = f"""
        SELECT Transaction_type, SUM(Transaction_count) as Count 
        FROM aggregated_transaction 
        WHERE State='{selected_state}' AND Year={selected_year} AND Quarter={selected_quarter}
        GROUP BY Transaction_type
    """
    df_cat = get_data(q_cat)
    fig_pie = px.pie(df_cat, values='Count', names='Transaction_type', hole=0.5,
                     color_discrete_sequence=px.colors.sequential.RdBu)
    st.plotly_chart(fig_pie, use_container_width=True)

with viz_col2:
    # Geographical Insights: Top Districts [cite: 8]
    st.subheader("Top Districts by Transaction Value")
    q_dist = f"""
        SELECT District, SUM(Transaction_Amount) as Amount 
        FROM map_transaction 
        WHERE State='{selected_state}' AND Year={selected_year} AND Quarter={selected_quarter}
        GROUP BY District ORDER BY Amount DESC LIMIT 10
    """
    df_dist = get_data(q_dist)
    fig_bar = px.bar(df_dist, x='Amount', y='District', orientation='h',
                     color='Amount', color_continuous_scale='Viridis')
    st.plotly_chart(fig_bar, use_container_width=True)

# ---------------------------------------------------------
# 6. Trend Analysis 
# ---------------------------------------------------------
st.subheader("Yearly Growth Trend (Transaction Value)")
q_trend = f"SELECT Year, SUM(Transaction_amount) as Amount FROM aggregated_transaction WHERE State='{selected_state}' GROUP BY Year"
df_trend = get_data(q_trend)
fig_line = px.line(df_trend, x="Year", y="Amount", markers=True)
st.plotly_chart(fig_line, use_container_width=True)