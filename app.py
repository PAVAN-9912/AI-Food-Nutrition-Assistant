import streamlit as st
import utils.calculator as calculator

# ----------------------------
# Page Configuration
# ----------------------------
st.set_page_config(
    page_title="AI Food & Nutrition Assistant",
    page_icon="🥗",
    layout="wide"
)

# ----------------------------
# Title
# ----------------------------
st.title("🥗 AI Food & Nutrition Assistant")
st.subheader("Health Calculator")

# ----------------------------
# User Inputs
# ----------------------------
age = st.number_input(
    "Enter your Age",
    min_value=1,
    max_value=100
)

gender = st.selectbox(
    "Select Gender",
    ["Male", "Female"]
)

weight = st.number_input(
    "Enter Weight (kg)",
    min_value=1.0,
    format="%.1f"
)

height = st.number_input(
    "Enter Height (cm)",
    min_value=1.0,
    format="%.1f"
)

activity = st.selectbox(
    "Activity Level",
    [
        "Sedentary",
        "Lightly Active",
        "Moderately Active",
        "Very Active",
        "Extra Active"
    ]
)

goal = st.selectbox(
    "Select Your Goal",
    [
        "Weight Loss",
        "Maintain Weight",
        "Weight Gain"
    ]
)

# ----------------------------
# Calculate Button
# ----------------------------
if st.button("Calculate"):

    bmi = calculator.calculate_bmi(weight, height)
    bmr = calculator.calculate_bmr(weight, height, age, gender)
    calories = calculator.calculate_daily_calories(bmr, activity)

    st.success(f"✅ BMI : {bmi}")
    st.info(f"🔥 BMR : {bmr} kcal/day")
    st.warning(f"🍽 Daily Calories : {calories} kcal/day")
    st.write(f"🎯 Goal : {goal}")