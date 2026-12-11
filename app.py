
import streamlit as st
import sys
import os
import html

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

from chatbot import (
    DialogueManager,
    process_farmer_message,
    reset_conversation
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Irrigation Scheduling Assistant",
    page_icon="🌱",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F6F8F5;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #173F35;
    color: white;
}

/* Sidebar text */
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown,
[data-testid="stSidebar"] .stCaption {
    color: white !important;
}

/* New Conversation button */
[data-testid="stSidebar"] .stButton > button {
    background-color: #F4F7F4 !important;
    color: #173F35 !important;
    -webkit-text-fill-color: #173F35 !important;
    border: 1px solid #DDE8DD !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

/* Button text */
[data-testid="stSidebar"] .stButton > button *,
[data-testid="stSidebar"] .stButton > button p,
[data-testid="stSidebar"] .stButton > button span,
[data-testid="stSidebar"] .stButton > button div {
    color: #173F35 !important;
    -webkit-text-fill-color: #173F35 !important;
    font-weight: 600 !important;
}

/* Button hover effect */
[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #DCE9DF !important;
    border-color: #A9C4AE !important;
    color: #173F35 !important;
}

/* Main page title */
.main-title {
    color: #173F35;
    font-size: 32px;
    font-weight: 700;
}

/* Subtitle */
.subtitle {
    color: #68776D;
    font-size: 15px;
}

/* Welcome card */
.welcome-card {
    background: white;
    padding: 28px;
    border-radius: 16px;
    border: 1px solid #E3EAE2;
    margin-bottom: 22px;
}

/* Irrigation assessment card */
.assessment-card {
    background: white;
    border: 1px solid #DDE8DD;
    border-radius: 14px;
    padding: 22px;
    margin-top: 12px;
    margin-bottom: 15px;
}

/* Assessment result */
.result-title {
    color: #173F35;
    font-size: 22px;
    font-weight: 700;
}

/* Assessment explanation */
.result-reason {
    color: #52645A;
    font-size: 15px;
    line-height: 1.6;
}

/* Chat messages */
.stChatMessage {
    background-color: white;
    border-radius: 12px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "dialogue" not in st.session_state:
    st.session_state.dialogue = DialogueManager()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "page" not in st.session_state:
    st.session_state.page = "Home"


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def open_assistant():
    st.session_state.page = "Irrigation Assistant"
    st.session_state.messages = []


def render_assessment(data):

    crop = html.escape(str(data["crop"]))
    soil_moisture = html.escape(str(data["soil_moisture"]))
    temperature = html.escape(str(data["temperature"]))
    rainfall = html.escape(str(data["rainfall"]))
    forecast = html.escape(str(data["forecast"]))
    decision = html.escape(str(data["decision"]))
    suggested_time = html.escape(str(data["suggested_time"]))
    reason = html.escape(str(data["reason"]))

    st.markdown("### 🌿 Irrigation Assessment")

    st.markdown(
        f"""
        <div class="assessment-card">
            <div class="result-title">
                {decision}
            </div>
            <hr>
            <b>Crop:</b> {crop}<br><br>
            <b>Soil moisture:</b> {soil_moisture}<br><br>
            <b>Temperature:</b> {temperature}<br><br>
            <b>Expected rainfall:</b> {rainfall}<br><br>
            <b>Mock weather forecast:</b> {forecast}<br><br>
            <b>Suggested irrigation time:</b> {suggested_time}<br><br>
            <div class="result-reason">
                <b>Why this recommendation?</b><br>
                {reason}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 🌱 Smart Farming")
    st.markdown("---")

    page = st.radio(
        "Navigation",
        ["Home", "Irrigation Assistant", "About"],
        key="page"
    )

    st.markdown("---")

    if st.button(
        "＋ New Conversation",
        use_container_width=True,
        key="new_conversation"
    ):

        reset_conversation(st.session_state.dialogue)
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    st.caption("AI-powered irrigation support")


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.markdown(
        '<div class="main-title">Welcome to Smart Irrigation 🌱</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Make informed irrigation decisions through a simple conversation.</div>',
        unsafe_allow_html=True
    )

    st.markdown("")

    st.markdown("""
    <div class="welcome-card">
        <h3 style="color:#173F35;">Smarter irrigation starts here</h3>
        <p style="color:#68776D;">
        Our Irrigation Scheduling Assistant helps farmers assess
        irrigation requirements using crop information, soil moisture
        and expected rainfall.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("What can the assistant help with?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🌾 Crop")
        st.write("Provide the crop you are growing.")

    with col2:
        st.markdown("### 💧 Soil")
        st.write("Share your current soil moisture.")

    with col3:
        st.markdown("### 🌧️ Rainfall")
        st.write("Provide expected rainfall.")

    st.button(
        "Open Irrigation Assistant",
        type="primary",
        on_click=open_assistant
    )


# --------------------------------------------------
# IRRIGATION ASSISTANT
# --------------------------------------------------

elif page == "Irrigation Assistant":

    st.markdown(
        '<div class="main-title">Irrigation Assistant 🌱</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Tell us about your crop and field conditions.</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.messages:

        st.markdown("""
        <div class="welcome-card">
            <h3 style="color:#173F35;">Hello, Farmer! 👋</h3>
            <p style="color:#68776D;">
            I can help you understand whether irrigation is required.
            Tell me about your crop to get started.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("**Try asking:**")
        st.caption("🌾 I am growing rice.")
        st.caption("💧 My soil moisture is 20%.")
        st.caption("🌧️ Expected rainfall is 10 mm.")

    # Display previous conversation

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            if message["role"] == "assistant" and message.get("assessment"):

                render_assessment(message["assessment"])

            else:
                st.write(message["content"])

    # Chat input

    user_input = st.chat_input("Type your message here...")

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):

            with st.spinner("Processing your message..."):

                response = process_farmer_message(
                    user_input,
                    st.session_state.dialogue
                )

            # Check whether the chatbot returned an assessment

            lines = response.splitlines()

            if any(line.startswith("Decision:") for line in lines):

                result = {}

                for line in lines:
                    if ":" in line:
                        key, value = line.split(":", 1)
                        result[key.strip().lower()] = value.strip()

                state = st.session_state.dialogue.state

                assessment = {
                    "crop": result.get(
                        "crop",
                        state.get("crop", "Not provided")
                    ),
                    "soil_moisture": result.get(
                        "soil moisture",
                        "Not provided"
                    ),
                    "temperature": result.get(
                        "temperature",
                        "Not provided"
                    ),
                    "rainfall": result.get(
                        "expected rainfall",
                        "Not provided"
                    ),
                    "forecast": result.get(
                        "mock weather forecast",
                        "Not available"
                    ),
                    "decision": result.get(
                        "decision",
                        "Assessment"
                    ),
                    "suggested_time": result.get(
                        "suggested irrigation time",
                        "Not available"
                    ),
                    "reason": result.get(
                        "reason",
                        ""
                    )
                }

                render_assessment(assessment)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "assessment": assessment
                })

            else:

                st.write(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

        st.rerun()


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.markdown(
        '<div class="main-title">About the Project 🌱</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="welcome-card">
        <h3 style="color:#173F35;">
            Irrigation Scheduling Assistant
        </h3>
        <p style="color:#68776D;">
            A conversational AI application designed to help farmers
            assess irrigation requirements based on crop information,
            soil moisture and expected rainfall.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Technology Stack")

    st.write("- Python")
    st.write("- Gemini API")
    st.write("- Streamlit")
    st.write("- Rule-based Irrigation Decision Engine")
    st.write("- Dialogue State Management")
