"""
charts.py
---------
Visualization utilities for the AI Body Fat & Fitness Planner.
Uses Plotly for interactive charts inside Streamlit.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


# ===================== BODY FAT GAUGE =====================
def bodyfat_gauge(value):
    """
    Gauge chart for body fat percentage
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': "Body Fat %"},
        gauge={
            'axis': {'range': [0, 50]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 14], 'color': "green"},
                {'range': [14, 20], 'color': "lightgreen"},
                {'range': [20, 25], 'color': "yellow"},
                {'range': [25, 50], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "black", 'width': 4},
                'thickness': 0.75,
                'value': value
            }
        }
    ))

    fig.update_layout(height=300)
    return fig


# ===================== BMI GAUGE =====================
def bmi_gauge(bmi):
    """
    Gauge chart for BMI
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=bmi,
        title={'text': "BMI"},
        gauge={
            'axis': {'range': [10, 40]},
            'steps': [
                {'range': [10, 18.5], 'color': "lightblue"},
                {'range': [18.5, 25], 'color': "green"},
                {'range': [25, 30], 'color': "yellow"},
                {'range': [30, 40], 'color': "red"}
            ]
        }
    ))

    fig.update_layout(height=300)
    return fig


# ===================== CALORIE BAR CHART =====================
def calorie_bar_chart(bmr, tdee, adjusted_calories):
    """
    Bar chart comparing BMR, TDEE, and target calories
    """
    values = {
        "BMR": bmr,
        "TDEE": tdee,
        "Target Intake": adjusted_calories
    }

    fig = px.bar(
        x=list(values.keys()),
        y=list(values.values()),
        labels={"x": "Metric", "y": "Calories (kcal)"},
        title="Daily Energy Comparison"
    )

    fig.update_layout(height=350)
    return fig


# ===================== WEEKLY WORKOUT DISTRIBUTION =====================
def weekly_workout_distribution(workout_plan):
    """
    Visualizes workout focus distribution across the week
    """
    data = [w["focus"] for w in workout_plan]
    df = pd.DataFrame({"Workout Focus": data})

    fig = px.histogram(
        df,
        x="Workout Focus",
        title="Weekly Workout Distribution"
    )

    fig.update_layout(height=350)
    return fig


# ===================== PROGRESS LINE CHART =====================
def progress_line_chart(history, metric):
    """
    Plots progress over sessions (body fat, weight, calories)
    """
    if not history or metric not in history[0]:
        return None

    df = pd.DataFrame(history)

    fig = px.line(
        df,
        y=metric,
        title=f"{metric} Progress Over Time",
        markers=True
    )

    fig.update_layout(height=350)
    return fig


# ===================== BODY FAT CATEGORY PIE =====================
def bodyfat_category_pie(bodyfat):
    """
    Pie chart showing fat vs lean mass estimate
    """
    fat = bodyfat
    lean = 100 - fat

    fig = px.pie(
        values=[fat, lean],
        names=["Fat Mass", "Lean Mass"],
        title="Body Composition Estimate"
    )

    fig.update_layout(height=350)
    return fig
