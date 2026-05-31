"""
health_metrics.py
-----------------
This module calculates health-related metrics such as:
- BMI
- BMR
- TDEE
- BMI Category & Risk
- Ideal Weight Range
- Calorie Adjustment Guidance

Used by app.py for AI-driven fitness recommendations.
"""

# ===================== BMI =====================
def calculate_bmi(weight, height):
    """
    Calculates Body Mass Index (BMI)
    weight: kg
    height: cm
    """
    return weight / (height / 100) ** 2


def bmi_category(bmi):
    """
    Returns BMI category and health risk
    """
    if bmi < 18.5:
        return "Underweight", "Risk of nutritional deficiency"
    elif bmi < 25:
        return "Normal", "Low health risk"
    elif bmi < 30:
        return "Overweight", "Moderate health risk"
    else:
        return "Obese", "High risk of cardiovascular disease"


def bmi_explanation(bmi):
    """
    Human-readable explanation for BMI
    """
    category, risk = bmi_category(bmi)
    return (
        f"Your BMI is classified as {category}. "
        f"This indicates a {risk}."
    )


# ===================== IDEAL WEIGHT =====================
def ideal_weight_range(height, gender):
    """
    Calculates ideal weight range based on BMI 18.5–24.9
    """
    height_m = height / 100
    min_weight = 18.5 * (height_m ** 2)
    max_weight = 24.9 * (height_m ** 2)

    if gender == "Male":
        buffer = 2
    else:
        buffer = 1

    return round(min_weight - buffer, 1), round(max_weight + buffer, 1)


# ===================== BMR =====================
def calculate_bmr(weight, height, age, gender):
    """
    Calculates Basal Metabolic Rate using Mifflin-St Jeor Equation
    """
    if gender == "Male":
        return 10 * weight + 6.25 * height - 5 * age + 5
    return 10 * weight + 6.25 * height - 5 * age - 161


def bmr_explanation(bmr):
    """
    Explains BMR in simple terms
    """
    return (
        f"Your BMR is {int(bmr)} kcal/day. "
        "This is the number of calories your body burns at rest."
    )


# ===================== TDEE =====================
def calculate_tdee(bmr, activity_level):
    """
    Calculates Total Daily Energy Expenditure (TDEE)
    """
    activity_factors = {
        "Sedentary": 1.2,
        "Light": 1.375,
        "Moderate": 1.55,
        "Active": 1.725
    }

    return bmr * activity_factors.get(activity_level, 1.2)


def tdee_explanation(tdee, goal):
    """
    Explains daily calorie needs based on goal
    """
    if goal == "Fat Loss":
        return (
            f"To lose fat safely, consume around {int(tdee - 500)} kcal/day."
        )
    elif goal == "Muscle Gain":
        return (
            f"To gain muscle, consume around {int(tdee + 300)} kcal/day."
        )
    else:
        return (
            f"To maintain your weight, consume around {int(tdee)} kcal/day."
        )


# ===================== CALORIE ADJUSTMENT =====================
def adjusted_calories(tdee, goal):
    """
    Adjusts calories automatically based on fitness goal
    """
    if goal == "Fat Loss":
        return tdee - 500
    elif goal == "Muscle Gain":
        return tdee + 300
    return tdee


# ===================== BODY TYPE RISK =====================
def body_fat_risk(bodyfat):
    """
    Estimates health risk based on body fat percentage
    """
    if bodyfat < 14:
        return "Excellent", "Low risk, high fitness level"
    elif bodyfat < 20:
        return "Good", "Healthy range"
    elif bodyfat < 25:
        return "Moderate", "Increased fat accumulation"
    else:
        return "High", "Elevated health risks, lifestyle changes recommended"


def body_fat_explanation(bodyfat):
    """
    Human-friendly body fat explanation
    """
    level, risk = body_fat_risk(bodyfat)
    return (
        f"Your body fat level is classified as {level}. "
        f"{risk}."
    )
