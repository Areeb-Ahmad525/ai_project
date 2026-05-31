import streamlit as st
import numpy as np
import pandas as pd

# ===================== IMPORT PROJECT MODULES =====================
from models.bodyfat_model import load_or_train_model

from logic.health_metrics import (
    calculate_bmi,
    calculate_bmr,
    calculate_tdee,
    bmi_category,
    bmi_explanation,
    ideal_weight_range,
    body_fat_explanation,
    adjusted_calories
)

from logic.workout_engine import generate_workout
from logic.diet_engine import generate_diet
from logic.weekly_planner import generate_weekly_plan

from visualization.charts import (
    bodyfat_gauge,
    bmi_gauge,
    calorie_bar_chart,
    bodyfat_category_pie
)

from utils.validators import validate_user_input
from utils.exporters import export_csv

# ===================== PAGE CONFIG =====================
st.set_page_config(
    page_title="AI Body Fat & Fitness Planner",
    layout="centered"
)

# ===================== GLOBAL STYLING =====================
st.markdown("""
<style>
.block-container {
    max-width: 900px;
    padding-top: 2rem;
}

h1, h2, h3 {
    text-align: center;
    font-weight: 700;
}

.section-card {
    background-color: #0f172a;
    padding: 1.6rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    box-shadow: 0 12px 30px rgba(0,0,0,0.45);
}

.center-text {
    text-align: center;
}

hr {
    border: none;
    height: 1px;
    background-color: #334155;
    margin: 2rem 0;
}
</style>
""", unsafe_allow_html=True)

# ===================== HEADER =====================
st.markdown("""
<div class="section-card center-text">
    <h1> AI Body Fat Predictor & Fitness Planner</h1>
    <p>
        Machine Learning powered body fat prediction with<br>
        <b>personalized workout, diet & health insights</b>
    </p>
</div>
""", unsafe_allow_html=True)

# ===================== LOAD MODEL =====================
@st.cache_resource
def load_model():
    return load_or_train_model()

model, mae = load_model()

st.caption(f" Model Mean Absolute Error (MAE): **{mae:.2f}%**")

# ===================== BODY MEASUREMENTS =====================
st.markdown("<div class='section-card'>", unsafe_allow_html=True)
st.markdown(" Body Measurements")

col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("Weight (kg)", 30.0, 250.0, 70.0)
    height = st.number_input("Height (cm)", 120, 230, 170)
    age = st.number_input("Age", 10, 100, 25)
    neck = st.number_input("Neck (inches)", 7.0, 25.0, 14.0)
    chest = st.number_input("Chest (inches)", 25.0, 60.0, 33.0)
    abdomen = st.number_input("Abdomen (inches)", 25.0, 70.0, 35.0)

with col2:
    hip = st.number_input("Hip (inches)", 25.0, 70.0, 37.0)
    thigh = st.number_input("Thigh (inches)", 15.0, 40.0, 24.0)
    knee = st.number_input("Knee (inches)", 10.0, 25.0, 15.0)
    biceps = st.number_input("Biceps (inches)", 8.0, 30.0, 13.0)
    forearm = st.number_input("Forearm (inches)", 7.0, 25.0, 10.0)
    wrist = st.number_input("Wrist (inches)", 4.0, 20.0, 7.0)

st.markdown("</div>", unsafe_allow_html=True)

# ===================== GOALS =====================
st.markdown("<div class='section-card'>", unsafe_allow_html=True)
st.markdown(" Goals & Lifestyle")

gender = st.selectbox("Gender", ["Male", "Female"])
goal = st.radio("Fitness Goal", ["Fat Loss", "Muscle Gain", "Maintenance"])
activity_level = st.selectbox(
    "Activity Level",
    ["Sedentary", "Light", "Moderate", "Active"]
)
diet_preference = st.selectbox("Diet Preference", ["Normal", "Vegetarian"])
workout_days = st.slider("Workout Days per Week", 3, 6, 4)

st.markdown("</div>", unsafe_allow_html=True)

# ===================== CENTERED BUTTON =====================
colA, colB, colC = st.columns([1, 2, 1])
with colB:
    predict = st.button(" Predict & Generate Plan", use_container_width=True)

# ===================== PREDICTION =====================
if predict:

    user_data = {
        "weight": weight,
        "height": height,
        "age": age,
        "neck": neck,
        "chest": chest,
        "abdomen": abdomen,
        "hip": hip,
        "thigh": thigh,
        "knee": knee,
        "biceps": biceps,
        "forearm": forearm,
        "wrist": wrist
    }

    valid, message = validate_user_input(user_data)
    if not valid:
        st.error(message)
        st.stop()

    features = np.array([[weight, neck, chest, abdomen, hip,
                          thigh, knee, biceps, forearm, wrist]])

    bodyfat = model.predict(features)[0]

    if bodyfat < 14:
        category = "Athlete"
    elif bodyfat < 20:
        category = "Fit"
    elif bodyfat < 25:
        category = "Average"
    else:
        category = "Obese"

    st.markdown("<div class='section-card center-text'>", unsafe_allow_html=True)
    st.success(f"Predicted Body Fat: {bodyfat:.2f}%")
    st.info(body_fat_explanation(bodyfat))
    st.markdown("</div>", unsafe_allow_html=True)

    st.plotly_chart(bodyfat_gauge(bodyfat), use_container_width=True)
    st.plotly_chart(bodyfat_category_pie(bodyfat), use_container_width=True)

    # ===================== HEALTH METRICS =====================
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.markdown(" Health Analysis")

    bmi = calculate_bmi(weight, height)
    bmr = calculate_bmr(weight, height, age, gender)
    tdee = calculate_tdee(bmr, activity_level)

    bmi_cat, bmi_color = bmi_category(bmi)

    col1, col2, col3 = st.columns(3)
    col1.metric("BMI", round(bmi, 2))
    col2.metric("BMR", int(bmr))
    col3.metric("TDEE", int(tdee))

    st.plotly_chart(bmi_gauge(bmi), use_container_width=True)
    st.info(f"**BMI Category:** {bmi_cat}")
    st.info(bmi_explanation(bmi))

    ideal_min, ideal_max = ideal_weight_range(height, gender)
    st.info(f"Ideal Weight Range: **{ideal_min} – {ideal_max} kg**")

    target_calories = adjusted_calories(tdee, goal)
    st.plotly_chart(
        calorie_bar_chart(bmr, tdee, target_calories),
        use_container_width=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # ===================== WORKOUT PLAN =====================
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.markdown(" Personalized Workout Plan")

    workouts = generate_workout(category, workout_days)

    for day, w in enumerate(workouts, 1):
        with st.expander(f"Day {day} – {w['focus']}"):
            st.write("Duration:", w["duration"])
            for ex in w["exercises"]:
                st.write(
                    f"- **{ex['name']}** | {ex['sets']}x{ex['reps']} | Rest {ex['rest']}"
                )

    st.markdown("</div>", unsafe_allow_html=True)

    # ===================== DIET PLAN =====================
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.markdown(" Personalized Diet Plan")

    diet = generate_diet(category, goal, tdee, diet_preference)

    st.metric("Target Calories", diet["Daily Calories"])
    st.json(diet["Macros"])

    for meal, foods in diet["Meals"].items():
        with st.expander(meal):
            for f in foods:
                st.write(f"- {f['name']} ({f['calories']} kcal)")

    for g in diet["Guidelines"]:
        st.write("•", g)

    st.markdown("</div>", unsafe_allow_html=True)

    # ===================== WEEKLY PLAN =====================
    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.markdown(" Weekly Plan")

    weekly_plan = generate_weekly_plan(workouts, diet)
    weekly_df = pd.DataFrame.from_dict(weekly_plan, orient="index")
    st.dataframe(weekly_df, use_container_width=True)

    st.download_button(
        "⬇ Download Plan (CSV)",
        export_csv(weekly_df),
        file_name="fitness_plan.csv",
        mime="text/csv"
    )

    st.markdown("</div>", unsafe_allow_html=True)

    # ===================== SESSION HISTORY =====================
    if "history" not in st.session_state:
        st.session_state.history = []

    st.session_state.history.append({
        "BodyFat (%)": round(bodyfat, 2),
        "BMI": round(bmi, 2),
        "Category": category,
        "Goal": goal,
        "Calories": int(target_calories)
    })

    st.markdown("<div class='section-card'>", unsafe_allow_html=True)
    st.markdown(" Session History")
    st.dataframe(pd.DataFrame(st.session_state.history), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
