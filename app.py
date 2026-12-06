
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Page Settings
st.set_page_config(
    page_title="Sahulat Data Dashboard",
    layout="wide"
)

st.title("📊 Sahulat Data Analysis Dashboard")
st.write("Bookings, Customers and Payments Analysis")

# Load Datasets
bookings = pd.read_csv("cleaned_bookings.csv")
customers = pd.read_csv("cleaned_customers.csv")
payments = pd.read_csv("cleaned_payments.csv")

# Sidebar
st.sidebar.title("Dashboard Menu")

option = st.sidebar.selectbox(
    "Select Dataset",
    ["Bookings", "Customers", "Payments"]
)

# Bookings Dashboard
if option == "Bookings":

    st.header("Bookings Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Bookings", len(bookings))
    col2.metric("Average Price", round(bookings["quoted_price_pkr"].mean(), 2))
    col3.metric("Total Areas", bookings["area"].nunique())

    st.subheader("Booking Status")
    fig, ax = plt.subplots()
    sns.countplot(data=bookings, x="status", ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("Bookings by Area")
    fig, ax = plt.subplots()
    bookings["area"].value_counts().plot(kind="bar", ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("Booking Channel")
    fig, ax = plt.subplots()
    sns.countplot(data=bookings, x="channel", ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("Bookings Data")
    st.dataframe(bookings)


# Customers Dashboard
elif option == "Customers":

    st.header("Customers Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Customers", len(customers))
    col2.metric("Total Cities", customers["city"].nunique())
    col3.metric("Missing Emails", customers["email"].isnull().sum())

    st.subheader("Customers by City")
    fig, ax = plt.subplots()
    customers["city"].value_counts().plot(kind="bar", ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("Customers by Gender")
    fig, ax = plt.subplots()
    sns.countplot(data=customers, x="gender", ax=ax)
    st.pyplot(fig)

    st.subheader("Customers Data")
    st.dataframe(customers)


# Payments Dashboard
elif option == "Payments":

    st.header("Payments Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Payments", len(payments))
    col2.metric(
        "Total Amount",
        round(pd.to_numeric(payments["amount_pkr"], errors="coerce").sum(), 2)
    )
    col3.metric(
        "Flagged Fraud",
        payments["is_flagged_fraud"].astype(str).str.lower().isin(["true", "1", "yes"]).sum()
    )

    st.subheader("Payment Methods")
    fig, ax = plt.subplots()
    sns.countplot(data=payments, x="method", ax=ax)
    plt.xticks(rotation=45)
    st.pyplot(fig)

    st.subheader("Payment Amount Distribution")
    fig, ax = plt.subplots()
    sns.histplot(
        pd.to_numeric(payments["amount_pkr"], errors="coerce").dropna(),
        kde=True,
        ax=ax
    )
    st.pyplot(fig)

    st.subheader("Payments Data")
    st.dataframe(payments)


# Footer
st.write("---")
st.write("Sahulat Track 2 | Data Cleaning and Analysis")
