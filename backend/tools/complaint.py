# backend/tools/complaint.py

from langchain.tools import tool

@tool
def register_complaint(issue: str):
    """
    Register a customer complaint to booking or service.
    """
    return f"""
Complaint registered successfully.

Issue: {issue}

Our support team will contact you shortly.
"""