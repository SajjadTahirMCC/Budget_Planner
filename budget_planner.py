import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Budget Planner", layout="centered")

st.title("💰 Personal Budget Planner")
st.write("Plan your income, expenses, and savings interactively")

# -----------------------------
# User Info
# -----------------------------
name = st.text_input("Enter your name")
month = st.date_input("Select Month")

# -----------------------------
# Income Section
# -----------------------------
income = st.number_input("Monthly Income", min_value=0, step=1000)

# -----------------------------
# Expense Input
# -----------------------------
st.subheader("Add Expenses")

expense_name = st.text_input("Expense Name")
expense_amount = st.number_input("Expense Amount", min_value=0, step=100)
expense_category = st.selectbox(
    "Category",
    ["Rent", "Food", "Transport", "Utilities", "Entertainment", "Other"]
)

# Session state to store expenses
if "expenses" not in st.session_state:
    st.session_state.expenses = []

if st.button("Add Expense"):
    st.session_state.expenses.append({
        "Name": expense_name,
        "Amount": expense_amount,
        "Category": expense_category
    })
    st.success("Expense added!")

# -----------------------------
# Expense Table
# -----------------------------
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)
    st.subheader("Expense List")
    st.dataframe(df)

    # -----------------------------
    # Filters
    # -----------------------------
    categories = st.multiselect(
        "Filter by Category",
        df["Category"].unique(),
        default=df["Category"].unique()
    )

    filtered_df = df[df["Category"].isin(categories)]

    # -----------------------------
    # Savings Goal
    # -----------------------------
    savings_goal = st.slider(
        "Savings Goal (% of income)",
        min_value=0,
        max_value=100,
        value=20
    )

    total_expense = filtered_df["Amount"].sum()
    savings = income - total_expense

    st.subheader("Summary")
    st.write(f"💸 **Total Expenses:** {total_expense}")
    st.write(f"💾 **Savings:** {savings}")

    if st.checkbox("Show Expense Chart"):
        fig, ax = plt.subplots()
        filtered_df.groupby("Category")["Amount"].sum().plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax
        )
        ax.set_ylabel("")
        st.pyplot(fig)

# -----------------------------
# Footer
# -----------------------------
st.write("---")
st.write("🖥️ Copyright ®️ Hafiz Muhammad Sajjad Tahir")
