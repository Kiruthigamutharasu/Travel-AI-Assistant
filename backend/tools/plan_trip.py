from langchain_core.tools import tool


@tool
def plan_trip(origin: str, destination: str, budget: int):
    """Create a travel plan based on cities and budget."""

    if budget < 3000:
        mode = "Bus"
    elif budget < 7000:
        mode = "Train"
    else:
        mode = "Flight"

    return (
        f"Trip Plan ✈️\n\n"
        f"Route: {origin} → {destination}\n"
        f"Recommended Mode: {mode}\n"
        f"Estimated Cost within ₹{budget}\n"
        f"Day 1: Arrival & hotel check-in\n"
        f"Day 2+: Explore major attractions."
    )