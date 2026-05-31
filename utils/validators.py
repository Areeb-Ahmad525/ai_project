"""
validators.py
-------------
This module handles all input validation for the AI Body Fat Predictor.
It ensures measurements are realistic, consistent, and safe before
being passed to the machine learning model.
"""

# ===================== BASIC VALIDATION =====================
def validate_measurements(abdomen, neck):
    """
    Validates abdomen vs neck ratio
    """
    if abdomen <= neck:
        return False
    return True


# ===================== RANGE VALIDATORS =====================
def validate_weight(weight):
    if weight < 30 or weight > 250:
        return False
    return True


def validate_height(height):
    if height < 120 or height > 230:
        return False
    return True


def validate_age(age):
    if age < 10 or age > 100:
        return False
    return True


# ===================== CIRCUMFERENCE VALIDATION =====================
def validate_circumference(value, min_val, max_val):
    """
    Generic validator for body measurements
    """
    if value < min_val or value > max_val:
        return False
    return True


def validate_all_circumferences(data):
    """
    Validates all circumference measurements at once
    """
    rules = {
        "neck": (7, 25),
        "chest": (25, 60),
        "abdomen": (25, 70),
        "hip": (25, 70),
        "thigh": (15, 40),
        "knee": (10, 25),
        "biceps": (8, 30),
        "forearm": (7, 25),
        "wrist": (4, 20)
    }

    for key, (min_v, max_v) in rules.items():
        if not validate_circumference(data[key], min_v, max_v):
            return False, f"{key.capitalize()} value is unrealistic."

    return True, "All measurements are valid."


# ===================== LOGICAL CONSISTENCY =====================
def logical_body_check(data):
    """
    Ensures realistic proportional relationships
    """
    if data["abdomen"] < data["chest"]:
        return False, "Abdomen should usually be larger than chest."
    if data["hip"] < data["abdomen"]:
        return False, "Hip should not be smaller than abdomen."
    if data["biceps"] > data["forearm"] + 5:
        return False, "Biceps value seems unrealistic."

    return True, "Logical consistency check passed."


# ===================== MASTER VALIDATOR =====================
def validate_user_input(data):
    """
    Central validation function
    """
    if not validate_weight(data["weight"]):
        return False, "Invalid weight value."

    if not validate_height(data["height"]):
        return False, "Invalid height value."

    if not validate_age(data["age"]):
        return False, "Invalid age value."

    valid, msg = validate_all_circumferences(data)
    if not valid:
        return False, msg

    valid, msg = logical_body_check(data)
    if not valid:
        return False, msg

    if not validate_measurements(data["abdomen"], data["neck"]):
        return False, "Abdomen must be greater than neck circumference."

    return True, "All validations passed successfully."
