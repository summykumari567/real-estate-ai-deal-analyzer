import streamlit as st
import pandas as pd
from utils.cashflow import calculate_cashflow
from utils.renovation import estimate_renovation_cost
from utils.scoring import score_deal

st.set_page_config(page_title="Real Estate AI Deal Analyzer")

st.title("🏠 Real Estate AI Deal Analyzer")

st.write(
    "Analyze property listings, estimate renovation costs, "
    "calculate cashflow, and score investment deals."
)

uploaded_file = st.file_uploader("Upload Property Image", type=["jpg", "png", "jpeg"])

property_price = st.number_input("Property Price ($)", min_value=0)
monthly_rent = st.number_input("Expected Monthly Rent ($)", min_value=0)
expenses = st.number_input("Monthly Expenses ($)", min_value=0)

if uploaded_file:
    renovation_cost = estimate_renovation_cost(uploaded_file)
    st.success(f"Estimated Renovation Cost: ${renovation_cost}")

if st.button("Analyze Deal"):
    cashflow = calculate_cashflow(monthly_rent, expenses)
    deal_score = score_deal(cashflow, renovation_cost if uploaded_file else 0)

    st.subheader("Analysis Result")
    st.write(f"Monthly Cashflow: ${cashflow}")
    st.write(f"Deal Score: {deal_score}/100")

    if deal_score >= 80:
        st.success("Excellent Investment Opportunity")
    elif deal_score >= 60:
        st.warning("Average Investment Opportunity")
    else:
        st.error("Risky Investment")