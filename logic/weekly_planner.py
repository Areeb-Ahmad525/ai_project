def generate_weekly_plan(workouts, diet):
    week = {}

    for day in range(1, 8):
        week[f"Day {day}"] = {
            "Workout": workouts[day % len(workouts)],
            "Diet": ", ".join(diet)
        }

    return week
