# backend/agent/state.py

"""
Conversation session memory.

Each browser tab (session_id) keeps
its own travel conversation state.
"""

# -----------------------------
# In-memory storage
# -----------------------------
sessions = {}


# -----------------------------
# Required booking fields
# -----------------------------
REQUIRED_FIELDS = [
    "origin",
    "destination",
    "date",
    "days",
    "people",
    "budget",
    "name",
    "email"
]


# ---------------------------------------------------
# GET / CREATE SESSION STATE
# ---------------------------------------------------
def get_state(session_id: str):
    """
    Returns session state.
    Creates a new one if user is new.
    """

    if session_id not in sessions:
        sessions[session_id] = {
            # ⭐ controls conversation flow
            "stage": "start",

            # ⭐ used for date confirmation step
            "confirmed_date": False,

            # optional future values
            "intent": None,
            "mode": None
        }

    return sessions[session_id]


# ---------------------------------------------------
# CHECK WHAT INFO IS STILL MISSING
# ---------------------------------------------------
def missing_fields(state: dict):
    """
    Returns list of required fields
    still not collected from user.
    """
    return [field for field in REQUIRED_FIELDS if field not in state]


# ---------------------------------------------------
# RESET SESSION (after booking/cancel)
# ---------------------------------------------------
def reset_state(session_id: str):
    """
    Completely clears user conversation.
    """
    if session_id in sessions:
        del sessions[session_id]