
import streamlit as st

st.set_page_config(
    page_title="Loan Eligibility Checker",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Loan Eligibility Checker")
st.write("Check whether you are eligible for a bank loan.")

st.header("Customer Details")

# Customer Information
name = st.text_input("Customer Name")
age = st.number_input("Age", min_value=18, max_value=100, value=25)

income = st.number_input(
    "Monthly Income (₹)",
    min_value=0,
    value=30000
)

credit_score = st.slider(
    "Credit Score",
    min_value=300,
    max_value=900,
    value=700
)

employment = st.selectbox(
    "Employment Type",
    ["Salaried", "Self Employed", "Business"]
)

st.header("Loan Details")

loan_amount = st.number_input(
    "Loan Amount (₹)",
    min_value=10000,
    value=500000,
    step=10000
)

tenure = st.selectbox(
    "Loan Tenure (Years)",
    [1, 2, 3, 5, 10, 15, 20]
)

interest_rate = st.selectbox(
    "Select Interest Rate (%)",
    [7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 11.0, 12.0]
)

# Eligibility Checking
if st.button("Check Loan Eligibility"):

    if name == "":
        st.warning("Please enter customer name.")

    else:
        if (
            age >= 21
            and age <= 60
            and income >= 25000
            and credit_score >= 650
        ):

            st.success("Congratulations! Loan Approved.")

            # EMI Calculation
            monthly_rate = interest_rate / (12 * 100)
            months = tenure * 12

            emi = (
                loan_amount * monthly_rate *
                (1 + monthly_rate) ** months
            ) / (
                (1 + monthly_rate) ** months - 1
            )

            total_payment = emi * months
            total_interest = total_payment - loan_amount

            st.subheader("Loan Summary")

            st.write("Customer:", name)
            st.write("Loan Amount:", f"₹{loan_amount:,.2f}")
            st.write("Interest Rate:", f"{interest_rate}%")
            st.write("Loan Tenure:", f"{tenure} Years")
            st.metric("Monthly EMI", f"₹{emi:,.2f}")
            st.metric("Total Interest", f"₹{total_interest:,.2f}")
            st.metric("Total Payment", f"₹{total_payment:,.2f}")
        else:
            st.error("Sorry! Customer is not eligible for this loan.")
            st.write("Eligibility Requirements:")
            st.write("- Age between 21 and 60 years")
            st.write("- Monthly income at least ₹25,000")
            st.write("- Credit score at least 650")
