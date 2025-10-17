import streamlit as st
import pandas as pd
import altair as alt

# --- Load dataset ---
df = pd.read_csv("dataset_190_braziltourism.csv")

st.set_page_config(page_title="Brazil Tourism Insights", layout="wide")
st.title("🇧🇷 Macaw: Brazil Tourism Insights Dashboard")
st.markdown("Explore general tourism patterns and get personalized travel insights!")

# --- TOP SECTION: General charts ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Age Distribution of Tourists")
    age_chart = alt.Chart(df).mark_bar(color="#4CAF50").encode(
        x=alt.X("Age:Q", bin=alt.Bin(maxbins=20), title="Age"),
        y=alt.Y("count()", title="Number of Tourists")
    )
    st.altair_chart(age_chart, use_container_width=True)

with col2:
    st.subheader("Income vs Travel Cost")
    scatter = alt.Chart(df).mark_circle(size=60, color="#2196F3").encode(
        x=alt.X("Income:Q", title="Income"),
        y=alt.Y("Travel_cost:Q", title="Travel Cost"),
        tooltip=["Age", "Income", "Travel_cost"]
    ).interactive()
    st.altair_chart(scatter, use_container_width=True)

# --- MIDDLE SECTION: User Input ---
st.markdown("---")
st.header("✈️ Personal Trip Estimator")

with st.form("user_input_form"):
    st.markdown("Please provide some basic information to personalize your travel estimate:")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        user_age = st.number_input("Your Age", min_value=10, max_value=100, value=30)
    with col2:
        user_gender = st.selectbox("Gender", options=["Male", "Female"])
    with col3:
        user_income = st.number_input("Monthly Income (R$)", min_value=0.0, value=500.0, step=100.0)
    with col4:
        user_traveltype = st.selectbox("Travel Type", options=["Active", "Passive"])

    submitted = st.form_submit_button("Calculate My Travel Insights")

# --- BOTTOM SECTION: Personalized output ---
if submitted:
    st.markdown("---")
    st.header("🧳 Your Estimated Travel Insights")

    # Dummy calculation for now
    estimated_cost = user_income * 0.15 + (100 if user_gender == "Female" else 80)
    st.metric(label="Estimated Travel Cost (R$)", value=f"{estimated_cost:.2f}")

    # Example: comparison to dataset averages
    avg_cost = df["Travel_cost"].mean()
    avg_income = df["Income"].mean()

    st.write(f"Average travel cost in the dataset: **R$ {avg_cost:.2f}**")
    st.write(f"Average income in the dataset: **R$ {avg_income:.2f}**")

    # Optional visualization: show user on scatter chart
    st.subheader("How You Compare to Others")
    df_user = pd.DataFrame({
        "Income": [user_income],
        "Travel_cost": [estimated_cost]
    })
    chart = (
        alt.Chart(df)
        .mark_circle(size=40, color="lightgray")
        .encode(x="Income", y="Travel_cost") +
        alt.Chart(df_user)
        .mark_point(size=150, color="red", shape="triangle-up")
        .encode(x="Income", y="Travel_cost")
    )
    st.altair_chart(chart, use_container_width=True)
