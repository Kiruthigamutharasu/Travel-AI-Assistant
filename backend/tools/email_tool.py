import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv
from pathlib import Path
from langchain.tools import tool

# load backend/.env safely
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


@tool
def send_email(email: str, message: str):
    """
    Sends booking or cancellation email to the user using Gmail SMTP.
    """

    sender = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")

    print("📧 EMAIL DEBUG")
    print("Sender:", sender)
    print("Password Loaded:", bool(password))
    print("Sending To:", email)

    if not sender or not password:
        return "❌ Email credentials not loaded"

    try:
        msg = MIMEText(message, "plain", "utf-8")
        msg["Subject"] = "✈️ Travel Assistant Ticket"
        msg["From"] = sender
        msg["To"] = email

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)

        print("✅ EMAIL SENT SUCCESS")
        return "Email Sent"

    except Exception as e:
        print("❌ EMAIL ERROR:", e)
        return f"Email failed: {e}"