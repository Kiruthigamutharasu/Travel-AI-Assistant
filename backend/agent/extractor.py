import re
from datetime import datetime, timedelta


def extract_entities(message: str):

    msg = message.lower().strip()
    data = {}

    # ---------------- INTENT ----------------
    if "cancel" in msg:
        data["intent"] = "cancel"
    elif "book" in msg:
        data["intent"] = "book"
    elif "plan" in msg or "trip" in msg:
        data["intent"] = "plan"

    # ---------------- ROUTE ----------------
    route = re.search(r"from\s+(.*?)\s+to\s+(.*)", msg)
    if route:
        data["origin"] = route.group(1).title()
        data["destination"] = route.group(2).title()
        return data

    # ---------------- DAYS ⭐ NEW ----------------
    days_match = re.search(r"(\d+)\s*(day|days)", msg)
    if days_match:
        data["days"] = days_match.group(1)

    # ---------------- PEOPLE ----------------
    people = re.search(r"\b\d+\b", msg)
    if people and "days" not in data:
        data["people"] = people.group()

    # ---------------- BUDGET ----------------
    if "budget" in msg or "₹" in msg or "rs" in msg:
        budget = re.search(r"\d+", msg)
        if budget:
            data["budget"] = budget.group()

    # ---------------- DATE ----------------
    if "next monday" in msg:
        today = datetime.today()
        days_ahead = (0 - today.weekday() + 7) % 7
        days_ahead = 7 if days_ahead == 0 else days_ahead
        next_monday = today + timedelta(days=days_ahead)

        data["date"] = next_monday.strftime("%Y-%m-%d")
        data["confirmed_date"] = False

    # ---------------- EMAIL ----------------
    email_match = re.search(
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
        message,
    )
    if email_match:
        data["email"] = email_match.group(0).lower()

    # ---------------- NAME ----------------
    name_match = re.search(r"(my name is|i am|i'm)\s+([a-zA-Z]+)", msg)
    if name_match:
        data["name"] = name_match.group(2).title()

    return data