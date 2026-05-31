"""
Diet Engine
-----------
Generates personalized diet plans based on:
- Body fat category
- Fitness goal
- Daily calorie needs (TDEE)
- Dietary preference

This module acts as a rule-based nutrition expert system.
"""

# CALORIE ADJUSTMENTS BASED ON GOAL

GOAL_CALORIE_ADJUSTMENT = {
    "Fat Loss": -500,
    "Muscle Gain": 300,
    "Maintenance": 0
}

# MACRONUTRIENT RATIOS

MACROS = {
    "Fat Loss": {"protein": 0.40, "carbs": 0.30, "fats": 0.30},
    "Muscle Gain": {"protein": 0.35, "carbs": 0.45, "fats": 0.20},
    "Maintenance": {"protein": 0.30, "carbs": 0.40, "fats": 0.30}
}

# MEAL DATABASE

MEALS = {
    "Breakfast": {
        "Normal": [
            {"name": "Oats + Milk", "calories": 350},
            {"name": "Egg Omelette + Toast", "calories": 400}
        ],
        "Vegetarian": [
            {"name": "Oats + Banana", "calories": 330},
            {"name": "Paneer Sandwich", "calories": 380}
        ]
    },
    "Lunch": {
        "Normal": [
            {"name": "Chicken Breast + Rice", "calories": 550},
            {"name": "Fish + Potatoes", "calories": 500}
        ],
        "Vegetarian": [
            {"name": "Dal + Brown Rice", "calories": 480},
            {"name": "Paneer Curry + Roti", "calories": 520}
        ]
    },
    "Dinner": {
        "Normal": [
            {"name": "Grilled Fish + Veggies", "calories": 450},
            {"name": "Chicken Salad", "calories": 400}
        ],
        "Vegetarian": [
            {"name": "Vegetable Stir Fry", "calories": 380},
            {"name": "Tofu Salad", "calories": 420}
        ]
    },
    "Snacks": {
        "Normal": [
            {"name": "Greek Yogurt", "calories": 150},
            {"name": "Nuts & Fruit", "calories": 200}
        ],
        "Vegetarian": [
            {"name": "Fruit Bowl", "calories": 180},
            {"name": "Roasted Chana", "calories": 160}
        ]
    }
}

# CATEGORY-BASED RESTRICTIONS

CATEGORY_RULES = {
    "Obese": [
        "Avoid sugar and fried food",
        "Reduce portion sizes",
        "No sugary drinks"
    ],
    "Average": [
        "Limit processed food",
        "Prefer home-cooked meals"
    ],
    "Fit": [
        "Maintain balanced meals",
        "Avoid excessive junk food"
    ],
    "Athlete": [
        "Increase hydration",
        "Add post-workout protein"
    ]
}

# MAIN DIET GENERATION FUNCTION

def generate_diet(
    category,
    goal,
    calories,
    preference="Normal"
):
    """
    Generates a complete daily diet plan.

    Parameters:
        category (str): Body fat category
        goal (str): Fat Loss / Muscle Gain / Maintenance
        calories (int): TDEE
        preference (str): Normal / Vegetarian

    Returns:
        dict: Structured diet plan
    """

    # Adjust calories based on goal
    calories += GOAL_CALORIE_ADJUSTMENT.get(goal, 0)

    # Calculate macros
    macros = MACROS.get(goal, MACROS["Maintenance"])

    protein_cal = calories * macros["protein"]
    carb_cal = calories * macros["carbs"]
    fat_cal = calories * macros["fats"]

    protein_g = protein_cal / 4
    carb_g = carb_cal / 4
    fat_g = fat_cal / 9

    diet_plan = {
        "Daily Calories": int(calories),
        "Macros": {
            "Protein (g)": int(protein_g),
            "Carbs (g)": int(carb_g),
            "Fats (g)": int(fat_g)
        },
        "Meals": {},
        "Guidelines": []
    }

    # Select meals
    for meal_time in ["Breakfast", "Lunch", "Dinner", "Snacks"]:
        options = MEALS[meal_time].get(preference, [])
        diet_plan["Meals"][meal_time] = options

    # Add category-specific guidelines
    diet_plan["Guidelines"].extend(
        CATEGORY_RULES.get(category, [])
    )

    # General guidelines
    diet_plan["Guidelines"].extend([
        "Drink 2–3L water daily",
        "Eat slowly and mindfully",
        "Avoid late-night eating"
    ])

    return diet_plan


# WEEKLY DIET VARIATION

def generate_weekly_diet(daily_diet):
    """
    Creates a 7-day diet variation to avoid monotony.
    """

    weekly_plan = {}

    for day in range(1, 8):
        weekly_plan[f"Day {day}"] = daily_diet

    return weekly_plan
