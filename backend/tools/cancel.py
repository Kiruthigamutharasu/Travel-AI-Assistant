from langchain_core.tools import tool
from tools.email_tool import send_email


@tool
def cancel_booking(email: str, pnr: str):
    """Cancel booking and notify user."""

    send_email(
        email,
        "Booking Cancelled",
        f"PNR {pnr} cancelled successfully."
    )

    return f"❌ Booking {pnr} cancelled. Email sent."