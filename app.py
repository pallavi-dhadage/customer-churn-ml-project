import streamlit as st
import pandas as pd
import joblib

st.title("Customer Churn Prediction App")

st.write("Upload customer data CSV to predict churn")

uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview", df.head())
