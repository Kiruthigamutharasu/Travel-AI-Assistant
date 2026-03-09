import streamlit as st
import requests
import uuid

# ---------------------------------
# PAGE SETTINGS
# ---------------------------------
st.set_page_config(
    page_title="Travel AI Assistant",
    page_icon="✈️",
    layout="centered"
)

API = "http://localhost:8000/chat"

# ---------------------------------
# SESSION MEMORY
# ---------------------------------
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

#  FIRST LOAD GREETING (FIX BLANK SCREEN)
if "messages" not in st.session_state:
    st.session_state.messages = [
        (
            "bot",
            "👋 Hi! I am your **Travel AI Assistant**.\n\n"
            "I can help you with:\n"
            "• Trip Planning\n"
            "• Flight / Bus Booking\n"
            "• Hotel Booking\n"
            "• Cancellation & Support\n\n"
            "👉 Where would you like to travel?"
        )
    ]

# ---------------------------------
# CLEAN UI STYLE
# ---------------------------------
st.markdown("""
<style>

/* FIX TOP CUT OFF */
.block-container {
    padding-top: 3rem !important;
    max-width: 850px;
}

/* NORMAL FONT */
html, body, [class*="css"] {
    font-size:16px !important;
}

/* TITLE */
.title {
    font-size:30px;
    font-weight:700;
    color:#6c5ce7;
    margin-top:10px;
}

.subtitle {
    color:#666;
    margin-bottom:15px;
}

/* USER MESSAGE */
.user {
    background:#6c5ce7;
    color:white;
    padding:12px 16px;
    border-radius:16px;
    margin:8px 0;
    text-align:right;
    width:fit-content;
    margin-left:auto;
}

/* BOT MESSAGE */
.bot {
    background:#f1f2f6;
    padding:12px 16px;
    border-radius:16px;
    margin:8px 0;
    width:fit-content;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# HEADER
# ---------------------------------
st.markdown('<div class="title">✈️ Travel AI Assistant</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Plan • Book • Cancel • Support</div>', unsafe_allow_html=True)

st.divider()

# ---------------------------------
# CHAT DISPLAY
# ---------------------------------
st.markdown("<div class='chat-wrapper'>", unsafe_allow_html=True)

for role, msg in st.session_state.messages:
    if role == "user":
        st.markdown(f"<div class='user'>{msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot'>{msg}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------------------------
# INPUT BOX
# ---------------------------------
message = st.chat_input("Type your message...")

if message:

    # add user message
    st.session_state.messages.append(("user", message))

    try:
        response = requests.post(
            API,
            json={
                "message": message,
                "session_id": st.session_state.session_id
            },
            timeout=60
        )

        reply = response.json().get("response", "No response")

    except Exception:
        reply = "⚠️ Backend not running. Start FastAPI first."

    # add bot reply
    st.session_state.messages.append(("bot", reply))

    st.rerun()