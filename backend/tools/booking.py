from langchain_core.tools import tool
import random
from tools.email_tool import send_email


@tool
def book_trip(name: str, email: str, mode: str):
    """Book travel and send confirmation email."""

    pnr = f"PNR{random.randint(10000,99999)}"

    send_email(
        email,
        "Booking Confirmed",
        f"Hi {name}, your {mode} booking is confirmed.\nPNR: {pnr}"
    )

    return f" Booking confirmed via {mode}. PNR: {pnr}"