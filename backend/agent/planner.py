# backend/agent/planner.py

def generate_plan(destination: str, days: int):

    plans = {
        "Delhi": [
            "Red Fort & Chandni Chowk exploration",
            "India Gate & Rashtrapati Bhavan visit",
            "Qutub Minar & Lotus Temple tour",
            "Akshardham Temple experience",
            "Local markets & street food walk"
        ],
        "Chennai": [
            "Marina Beach & Lighthouse",
            "Kapaleeshwarar Temple visit",
            "Mahabalipuram day trip",
            "Shopping at T Nagar",
            "ECR coastal drive"
        ]
    }

    activities = plans.get(
        destination,
        ["City sightseeing", "Local food exploration", "Cultural visit"]
    )

    plan_text = f" {days}-Day Travel Plan for {destination}\n\n"

    for i in range(days):
        activity = activities[i % len(activities)]
        plan_text += f"Day {i+1} — {activity}\n"

    return plan_text