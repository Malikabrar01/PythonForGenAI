import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title="Personal Finance Dashboard",
    page_icon="💰",
    layout="wide",
)


st.title("Personal Finance Dashboard")
st.write("Upload your expense CSV file to analyse your spending habits.")


st.sidebar.header("Upload your data")
uploaded_file = st.sidebar.file_uploader("Upload CSV file:", type=["csv"])


if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)


    #Convert date type
    df["Date"] = pd.to_datetime(df["Date"])


    st.sidebar.header("Filters")


    categories = df["Category"].unique()
    payment_modes = df["Payment_Mode"].unique()


    category_filter = st.sidebar.multiselect(
        "Select Category",
        options=categories,
        default=categories,
    )
    payment_filter = st.sidebar.multiselect(
        "Payment Mode",
        options=payment_modes,
        default=payment_modes,
    )


    filtered_df = df[
        df["Category"].isin(category_filter)
        & df["Payment_Mode"].isin(payment_filter)
    ].copy()


    #Top Matrics
    total_spent = filtered_df["Amount"].sum()
    avg_spent = filtered_df["Amount"].mean()
    max_spent = filtered_df["Amount"].max()


    col1 ,col2 ,col3 =st.columns(3)


    col1.metric("Total Spending", f"Rs.{total_spent:,.2f}")
    col2.metric("Avg Spending", f"Rs.{avg_spent:,.2f}")
    col3.metric("Max Spending", f"Rs.{max_spent:,.2f}")


    st.divider()


    #Category Analysis


    st.subheader("Spending By Category")


    category_data = filtered_df.groupby("Category")["Amount"].sum()
    fig1, ax1 = plt.subplots(figsize=(4,2))
    category_data.plot(kind="bar", ax=ax1)
    ax1.set_ylabel("Amount Spent")
    ax1.set_xlabel("Category")


    st.pyplot(fig1, use_container_width=False)


    st.divider()


    #Monthly spending
    st.subheader("Monthly spending trend")
    filtered_df["Month"] = filtered_df["Date"].dt.to_period("M")
    monthly_data = filtered_df.groupby("Month")["Amount"].sum()


    fig2, ax2= plt.subplots(figsize=(4,2))
    monthly_data.plot(kind="line",marker="o",ax=ax2)
    ax2.set_ylabel("Amount spent")
    ax2.set_xlabel("Month")
    st.pyplot(fig2,use_container_width=False)
    st.divider()

    #Raw data
    st.subheader("Transaction data")
    st.dataframe(filtered_df)

else:
    st.info("Please upload a csv file to begin analysis")