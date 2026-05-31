"""
workout_engine.py
-----------------
Generates structured workout plans based on body fat category,
training frequency, and fitness level.
"""

from typing import List, Dict


# ===================== WORKOUT DATABASE =====================

WORKOUT_PLANS: Dict[str, List[Dict]] = {

    "Athlete": [
        {
            "focus": "Chest & Triceps",
            "duration": "70 mins",
            "intensity": "High",
            "exercises": [
                {"name": "Bench Press", "sets": 4, "reps": 8, "rest": "60s"},
                {"name": "Incline Dumbbell Press", "sets": 3, "reps": 10, "rest": "60s"},
                {"name": "Chest Fly", "sets": 3, "reps": 12, "rest": "45s"},
                {"name": "Tricep Dips", "sets": 3, "reps": 12, "rest": "45s"},
                {"name": "Cable Pushdowns", "sets": 3, "reps": 15, "rest": "45s"},
            ],
        },
        {
            "focus": "Back & Biceps",
            "duration": "65 mins",
            "intensity": "High",
            "exercises": [
                {"name": "Pull-ups", "sets": 4, "reps": 8, "rest": "60s"},
                {"name": "Barbell Rows", "sets": 4, "reps": 10, "rest": "60s"},
                {"name": "Lat Pulldown", "sets": 3, "reps": 12, "rest": "45s"},
                {"name": "Barbell Curl", "sets": 3, "reps": 12, "rest": "45s"},
            ],
        },
        {
            "focus": "Legs",
            "duration": "75 mins",
            "intensity": "High",
            "exercises": [
                {"name": "Squats", "sets": 4, "reps": 8, "rest": "90s"},
                {"name": "Leg Press", "sets": 3, "reps": 12, "rest": "60s"},
                {"name": "Leg Curl", "sets": 3, "reps": 12, "rest": "60s"},
                {"name": "Standing Calf Raises", "sets": 4, "reps": 15, "rest": "45s"},
            ],
        },
        {
            "focus": "Shoulders",
            "duration": "60 mins",
            "intensity": "Moderate",
            "exercises": [
                {"name": "Overhead Press", "sets": 4, "reps": 8, "rest": "60s"},
                {"name": "Lateral Raises", "sets": 3, "reps": 12, "rest": "45s"},
                {"name": "Rear Delt Fly", "sets": 3, "reps": 12, "rest": "45s"},
            ],
        },
        {
            "focus": "HIIT + Abs",
            "duration": "45 mins",
            "intensity": "Very High",
            "exercises": [
                {"name": "Burpees", "sets": 4, "reps": 15, "rest": "30s"},
                {"name": "Mountain Climbers", "sets": 3, "reps": 30, "rest": "30s"},
                {"name": "Plank", "sets": 3, "reps": "60 sec", "rest": "30s"},
            ],
        },
    ],

    "Fit": [
        {
            "focus": "Upper Body",
            "duration": "60 mins",
            "intensity": "Moderate",
            "exercises": [
                {"name": "Push-ups", "sets": 4, "reps": 15, "rest": "45s"},
                {"name": "Lat Pulldown", "sets": 3, "reps": 12, "rest": "45s"},
                {"name": "Dumbbell Shoulder Press", "sets": 3, "reps": 12, "rest": "45s"},
            ],
        },
        {
            "focus": "Lower Body",
            "duration": "55 mins",
            "intensity": "Moderate",
            "exercises": [
                {"name": "Bodyweight Squats", "sets": 4, "reps": 20, "rest": "45s"},
                {"name": "Lunges", "sets": 3, "reps": 12, "rest": "45s"},
            ],
        },
        {
            "focus": "Cardio",
            "duration": "45 mins",
            "intensity": "Moderate",
            "exercises": [
                {"name": "Jogging", "sets": 1, "reps": "30 mins", "rest": "-"},
                {"name": "Cycling", "sets": 1, "reps": "20 mins", "rest": "-"},
            ],
        },
        {
            "focus": "Core",
            "duration": "40 mins",
            "intensity": "Low",
            "exercises": [
                {"name": "Crunches", "sets": 3, "reps": 20, "rest": "30s"},
                {"name": "Leg Raises", "sets": 3, "reps": 15, "rest": "30s"},
            ],
        },
    ],

    "Average": [
        {
            "focus": "Full Body",
            "duration": "45 mins",
            "intensity": "Low",
            "exercises": [
                {"name": "Jump Squats", "sets": 3, "reps": 15, "rest": "30s"},
                {"name": "Push-ups", "sets": 3, "reps": 12, "rest": "30s"},
                {"name": "Plank", "sets": 3, "reps": "45 sec", "rest": "30s"},
            ],
        },
        {
            "focus": "Cardio",
            "duration": "35 mins",
            "intensity": "Low",
            "exercises": [
                {"name": "Brisk Walking", "sets": 1, "reps": "30 mins", "rest": "-"},
            ],
        },
        {
            "focus": "Strength",
            "duration": "40 mins",
            "intensity": "Low",
            "exercises": [
                {"name": "Resistance Band Rows", "sets": 3, "reps": 15, "rest": "30s"},
            ],
        },
    ],

    "Obese": [
        {
            "focus": "Walking",
            "duration": "30 mins",
            "intensity": "Very Low",
            "exercises": [
                {"name": "Walking", "sets": 1, "reps": "30 mins", "rest": "-"},
            ],
        },
        {
            "focus": "Light Bodyweight",
            "duration": "25 mins",
            "intensity": "Very Low",
            "exercises": [
                {"name": "Chair Squats", "sets": 3, "reps": 10, "rest": "45s"},
                {"name": "Wall Push-ups", "sets": 3, "reps": 10, "rest": "45s"},
            ],
        },
        {
            "focus": "Low-impact Cardio",
            "duration": "30 mins",
            "intensity": "Very Low",
            "exercises": [
                {"name": "Stationary Cycling", "sets": 1, "reps": "20 mins", "rest": "-"},
            ],
        },
    ],
}


# ===================== WORKOUT GENERATOR =====================

def generate_workout(category: str, days: int) -> List[Dict]:
    """
    Generate structured workout plans based on category and days.
    """
    workouts = WORKOUT_PLANS.get(category, [])
    return workouts[:days]
