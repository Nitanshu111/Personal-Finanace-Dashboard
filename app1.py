import streamlit as st
import pandas as pd

# ---------- FUNCTIONS ----------

def load_data(file):
    df = pd.read_csv(file)
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def categorize_expense(desc):
    desc = desc.lower()

    if any(word in desc for word in ['starbucks', 'mcdonalds']):
        return "Food & Drink"

    if any(word in desc for word in ['uber', 'shell']):
        return "Transport"

    if any(word in desc for word in ['netflix', 'apple']):
        return "Subscription"

    if any(word in desc for word in ['walmart', 'amazon', 'target']):
        return "Shopping"

    if 'rent' in desc:
        return "Rent/Housing"

    return "Other"


def get_summary(df):
    return df.groupby('Category')['Amount'].sum().sort_values(ascending=False)


# ---------- STREAMLIT UI ----------

st.set_page_config(page_title="Expense Tracker", layout="centered")
st.title("💸 Monthly Expense Tracker")

uploaded_file = st.file_uploader("Upload your expense CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        data = load_data(uploaded_file)

        # Categorize expenses
        data['Category'] = data['Descriptions'].apply(categorize_expense)

        total_spent = data['Amount'].sum()
        category_totals = get_summary(data)

        st.subheader("📊 Finance Report")
        st.metric("Total Spent This Month", f"${total_spent:,.2f}")

        st.subheader("📂 Spending by Category")
        st.dataframe(category_totals)

        st.subheader("📈 Category-wise Chart")
        st.bar_chart(category_totals)

        # Largest purchase
        most_expensive = data.loc[data['Amount'].idxmax()]
        st.subheader("🔥 Largest Purchase")
        st.write(
            f"**{most_expensive['Descriptions']}** — ${most_expensive['Amount']}"
        )

        st.subheader("🧾 Full Expense Table")
        st.dataframe(data)

    except Exception as e:
        st.error(f"Something went wrong: {e}")

else:
    st.info("👆 Upload a CSV file to get started")
