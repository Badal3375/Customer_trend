import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Customer Shopping Trends", layout="wide")

df = pd.read_csv("customer_shopping.csv")

st.title("🛒 Customer Shopping Trends Dashboard")

# Sidebar Filters
st.sidebar.header("Filters")
category = st.sidebar.multiselect("Category", df["Category"].unique())
city = st.sidebar.multiselect("City", df["City"].unique())

if category:
    df = df[df["Category"].isin(category)]
if city:
    df = df[df["City"].isin(city)]

# KPIs
c1, c2, c3 = st.columns(3)
c1.metric("Total Sales", f"₹ {df['PurchaseAmount'].sum():,.0f}")
c2.metric("Average Purchase", f"₹ {df['PurchaseAmount'].mean():,.0f}")
c3.metric("Customers", df["CustomerID"].nunique())

# Charts
st.subheader("Category-wise Sales")
fig1, ax1 = plt.subplots()
sns.barplot(x="Category", y="PurchaseAmount", data=df, ax=ax1)
plt.xticks(rotation=45)
st.pyplot(fig1)

st.subheader("Gender-wise Spending")
fig2, ax2 = plt.subplots()
sns.boxplot(x="Gender", y="PurchaseAmount", data=df, ax=ax2)
st.pyplot(fig2)

df["PurchaseDate"] = pd.to_datetime(df["PurchaseDate"])
df["Month"] = df["PurchaseDate"].dt.to_period("M")
monthly_sales = df.groupby("Month")["PurchaseAmount"].sum()

st.subheader("Monthly Sales Trend")
st.line_chart(monthly_sales)
