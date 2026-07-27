import streamlit as st
import utils.calculator as calculator
from agents.meal_agent import generate_meal_plan

# --------------------------------
# Page Configuration
# --------------------------------
st.set_page_config(
    page_title="AI Food & Nutrition Assistant",
    page_icon="🥗",
    layout="wide"
)

st.title("🥗 AI Food & Nutrition Assistant")
st.subheader("AI Health Calculator")

# --------------------------------
# User Details
# --------------------------------

age = st.number_input(
    "Age",
    min_value=1,
    max_value=100
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

weight = st.number_input(
    "Weight (kg)",
    min_value=1.0,
    format="%.1f"
)

height = st.number_input(
    "Height (cm)",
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
    "Goal",
    [
        "Weight Loss",
        "Maintain Weight",
        "Weight Gain"
    ]
)

# --------------------------------
# New User Preferences
# --------------------------------

diet = st.selectbox(
    "Diet Preference",
    [
        "Vegetarian",
        "Non-Vegetarian",
        "Vegan"
    ]
)

cuisine = st.selectbox(
    "Preferred Cuisine",
    [
        "South Indian",
        "North Indian",
        "Indian",
        "Chinese",
        "Italian"
    ]
)

allergy = st.selectbox(
    "Food Allergy",
    [
        "None",
        "Milk",
        "Egg",
        "Nuts",
        "Seafood"
    ]
)

# --------------------------------
# Generate AI Meal Plan
# --------------------------------

if st.button("Generate AI Meal Plan"):

    bmi = calculator.calculate_bmi(weight, height)

    bmr = calculator.calculate_bmr(
        weight,
        height,
        age,
        gender
    )

    calories = calculator.calculate_daily_calories(
        bmr,
        activity
    )

    st.success(f"✅ BMI : {bmi}")
    st.info(f"🔥 BMR : {bmr} kcal/day")
    st.warning(f"🍽 Daily Calories : {calories} kcal/day")

    with st.spinner("🤖 Gemini is generating your personalized meal plan..."):

        meal_plan = generate_meal_plan(
            age,
            gender,
            weight,
            height,
            calories,
            goal,
            diet,
            cuisine,
            allergy
        )

    st.subheader("🥗 Your Personalized AI Meal Plan")

    st.markdown(meal_plan)