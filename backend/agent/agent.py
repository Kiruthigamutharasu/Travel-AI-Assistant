import random
import string
import sqlite3

from agent.state import get_state, missing_fields, reset_state
from agent.extractor import extract_entities
from agent.planner import generate_plan
from tools.email_tool import send_email
from db.database import DB_NAME


QUESTIONS = {
    "origin": "Where are you travelling from?",
    "destination": "Where would you like to go?",
    "date": "When is your travel date?",
    "days": "How many days are you planning to stay?",
    "people": "How many travellers?",
    "budget": "What is your budget?",
    "name": "May I know your name?",
    "email": "Please provide your email.",
}


def generate_pnr():
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=6))


def run_agent(message: str, session_id: str):

    state = get_state(session_id)
    msg = message.lower().strip()
    data = extract_entities(message)

    for k, v in data.items():
        if v and k not in state:
            state[k] = v

    # =================================================
    # CANCEL
    # =================================================
    if "cancel" in msg:
        state["stage"] = "cancel"
        return "Please provide your PNR to cancel."

    if state.get("stage") == "cancel":

        pnr = message.upper()

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        cursor.execute("SELECT email, status FROM bookings WHERE pnr = ?", (pnr,))
        booking = cursor.fetchone()

        if not booking:
            conn.close()
            return "No booking found with this PNR."

        if booking[1] == "CANCELLED":
            conn.close()
            return "This ticket is already cancelled."

        cursor.execute(
            "UPDATE bookings SET status = 'CANCELLED' WHERE pnr = ?",
            (pnr,),
        )

        conn.commit()
        conn.close()

        # Send cancel email
        if booking[0]:
            send_email.invoke({
                "email": booking[0],
                "message": f"""
❌ Travel Ticket Cancelled

PNR: {pnr}

Your booking has been cancelled successfully.
"""
            })

        reset_state(session_id)
        return f"Booking {pnr} cancelled successfully."

    # =================================================
    # RESCHEDULE
    # =================================================
    if "reschedule" in msg:
        state["stage"] = "reschedule"
        return "Please provide your PNR to reschedule."

    if state.get("stage") == "reschedule":

        pnr = message.upper()

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        cursor.execute("SELECT email, status FROM bookings WHERE pnr = ?", (pnr,))
        booking = cursor.fetchone()

        if not booking:
            conn.close()
            return "No booking found with this PNR."

        if booking[1] == "CANCELLED":
            conn.close()
            return "Cannot reschedule a cancelled ticket."

        state["reschedule_pnr"] = pnr
        state["reschedule_email"] = booking[0]
        state["stage"] = "new_date"

        conn.close()
        return "Please provide new travel date (YYYY-MM-DD)."

    if state.get("stage") == "new_date":

        new_date = message

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE bookings
            SET date = ?, status = 'RESCHEDULED'
            WHERE pnr = ?
        """, (new_date, state["reschedule_pnr"]))

        conn.commit()
        conn.close()

        # Send reschedule email
        if state.get("reschedule_email"):
            send_email.invoke({
                "email": state["reschedule_email"],
                "message": f"""
🔄 Travel Ticket Rescheduled

PNR: {state['reschedule_pnr']}
New Date: {new_date}

Your booking has been successfully rescheduled.
"""
            })

        reset_state(session_id)
        return "Your booking has been rescheduled successfully."

    # =================================================
    # COMPLAINT (FIXED EMAIL FETCH)
    # =================================================
    if "complaint" in msg:
        state["stage"] = "complaint"
        return "Please provide your PNR."

    if state.get("stage") == "complaint":

        pnr = message.upper()

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        # Fetch email from bookings table
        cursor.execute("SELECT email FROM bookings WHERE pnr = ?", (pnr,))
        result = cursor.fetchone()

        if not result:
            conn.close()
            return "No booking found with this PNR."

        state["complaint_pnr"] = pnr
        state["complaint_email"] = result[0]
        state["stage"] = "complaint_text"

        conn.close()
        return "Please describe your complaint."

    if state.get("stage") == "complaint_text":

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO complaints (pnr, email, message)
            VALUES (?, ?, ?)
        """, (
            state["complaint_pnr"],
            state["complaint_email"],
            message
        ))

        conn.commit()
        conn.close()

        reset_state(session_id)
        return "Your complaint has been recorded successfully."

    # =================================================
    # NORMAL TRIP FLOW
    # =================================================

    if state["stage"] == "start":
        state["stage"] = "collect"
        return "Where are you travelling from?"

    if state["stage"] == "collect":

        missing = missing_fields(state)

        if missing:
            return QUESTIONS[missing[0]]

        state["stage"] = "planning"

    if state["stage"] == "planning":

        plan = generate_plan(state["destination"], int(state["days"]))
        state["stage"] = "transport"

        return plan + "\nChoose transport: Flight / Bus / Train"

    if state["stage"] == "transport":

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT type, price FROM transports
            WHERE origin = ? AND destination = ?
        """, (state["origin"], state["destination"]))

        options = cursor.fetchall()
        conn.close()

        if not options:
            return "No transport found."

        state["stage"] = "booking"

        response = "Available options:\n"
        for o in options:
            response += f"{o[0]} - ₹{o[1]}\n"

        return response

    if state["stage"] == "booking":

        state["pnr"] = generate_pnr()

        conn = sqlite3.connect(DB_NAME,timeout=10,check_same_thread=False)
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO bookings
            (pnr, name, email, origin, destination, date, mode, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            state["pnr"],
            state["name"],
            state["email"],
            state["origin"],
            state["destination"],
            state["date"],
            "Flight",
            "BOOKED"
        ))

        conn.commit()
        conn.close()

        if state.get("email"):
            send_email.invoke({
                "email": state["email"],
                "message": f"""
✈️ Travel Booking Confirmed

Passenger: {state['name']}
Route: {state['origin']} → {state['destination']}
Date: {state['date']}
PNR: {state['pnr']}

Have a pleasant journey!
"""
            })

        pnr = state["pnr"]
        reset_state(session_id)

        return f"Booking confirmed. PNR: {pnr}"

    return "How can I help you?"