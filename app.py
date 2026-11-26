
import streamlit as st
import datetime
from assistant import listen, handle_command

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="NOVA | AI Voice Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------
if "command" not in st.session_state:
    st.session_state.command = "Waiting for your voice..."

if "response" not in st.session_state:
    st.session_state.response = "Hello! I'm Nova. How can I assist you today?"

if "history" not in st.session_state:
    st.session_state.history = []

if "status" not in st.session_state:
    st.session_state.status = "Online"


# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 5%, rgba(0, 210, 255, 0.12), transparent 35%),
        radial-gradient(ellipse at 90% 20%, rgba(139, 92, 246, 0.14), transparent 35%),
        #080d19;
    color: #f1f5f9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0c1424;
    border-right: 1px solid rgba(148,163,184,0.15);
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, rgba(14,165,233,0.16),
                rgba(139,92,246,0.18));
    border: 1px solid rgba(125,211,252,0.22);
    border-radius: 24px;
    padding: 32px;
    margin-bottom: 24px;
    box-shadow: 0 15px 50px rgba(0,0,0,0.22);
}

.eyebrow {
    color: #67e8f9;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-title {
    font-size: 48px;
    font-weight: 800;
    letter-spacing: -2px;
    margin: 10px 0 5px 0;
    color: #ffffff;
}

.hero-subtitle {
    color: #a5b4c9;
    font-size: 15px;
}

.panel {
    background: rgba(17, 27, 46, 0.88);
    border: 1px solid rgba(148,163,184,0.16);
    border-radius: 20px;
    padding: 24px;
    min-height: 155px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.15);
}

.panel-label {
    color: #94a3b8;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 15px;
}

.panel-value {
    color: #f8fafc;
    font-size: 19px;
    font-weight: 600;
    line-height: 1.6;
    overflow-wrap: anywhere;
}

.mic-panel {
    background: linear-gradient(145deg, rgba(14,165,233,0.13),
                rgba(139,92,246,0.12));
    border: 1px solid rgba(103,232,249,0.25);
    border-radius: 24px;
    padding: 30px;
    text-align: center;
    margin: 20px 0;
}

.mic-icon {
    font-size: 48px;
    margin-bottom: 8px;
}

.mic-title {
    color: white;
    font-size: 23px;
    font-weight: 700;
}

.mic-description {
    color: #94a3b8;
    font-size: 13px;
}

.status-pill {
    display: inline-block;
    background: rgba(34,197,94,0.12);
    color: #4ade80;
    border: 1px solid rgba(74,222,128,0.25);
    border-radius: 30px;
    padding: 7px 14px;
    font-size: 12px;
    font-weight: 700;
}

.section-heading {
    color: #f8fafc;
    font-size: 20px;
    font-weight: 700;
    margin: 18px 0;
}

div.stButton > button {
    background: linear-gradient(100deg, #0891b2, #6366f1);
    color: white;
    border: 0;
    border-radius: 13px;
    padding: 13px 18px;
    font-weight: 700;
    min-height: 48px;
    transition: 0.2s ease;
}

div.stButton > button:hover {
    border: 1px solid #67e8f9;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(34,211,238,0.18);
}

div[data-testid="stMetric"] {
    background: rgba(17,27,46,0.85);
    padding: 17px;
    border: 1px solid rgba(148,163,184,0.15);
    border-radius: 16px;
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

hr {
    border-color: rgba(148,163,184,0.15);
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------------- COMMAND PROCESSING ----------------
def process_command(command):
    if not command:
        return

    try:
        # Send command to the complete Nova command engine
        response = handle_command(command)

        if not response:
            response = "Sorry, I couldn't process that command."

        # Update dashboard
        st.session_state.command = command
        st.session_state.response = response

        # Save conversation history
        st.session_state.history.insert(0, {
            "command": command,
            "response": response,
            "time": datetime.datetime.now().strftime("%I:%M:%S %p")
        })

        # Keep only the latest 8 conversations
        st.session_state.history = st.session_state.history[:8]

    except Exception as error:
        st.error(f"Nova encountered an error: {error}")


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 🤖 NOVA")
    st.caption("PERSONAL AI ASSISTANT")

    st.divider()

    st.markdown("### SYSTEM STATUS")
    st.markdown(
        '<span class="status-pill">● SYSTEM ONLINE</span>',
        unsafe_allow_html=True
    )

    st.write("")
    st.markdown("### CAPABILITIES")
    st.write("🎙️ Voice Recognition")
    st.write("🔊 Female Voice Response")
    st.write("🕒 Real-time Clock")
    st.write("📅 Date Information")
    st.write("🧮 Smart Calculator")
    st.write("💻 Desktop Applications")
    st.write("🌐 Web Browser Commands")
    st.write("💬 Smart Commands")

    st.divider()

    st.markdown("### ABOUT NOVA")
    st.caption(
        "A Python-powered personal voice assistant "
        "built using SpeechRecognition, pyttsx3 and Streamlit."
    )

    if st.button("Clear Activity History", use_container_width=True):
        st.session_state.history = []
        st.rerun()


# ---------------- MAIN HERO ----------------
st.markdown("""
<div class="hero">
    <div class="eyebrow">YOUR INTELLIGENT COMPANION</div>
    <div class="hero-title">Hello, I'm NOVA<span style="color:#67e8f9">.</span></div>
    <div class="hero-subtitle">
        A smarter way to interact with your computer.
        Speak naturally. Let Nova handle the rest.
    </div>
    <br>
    <span class="status-pill">● ALL SYSTEMS OPERATIONAL</span>
</div>
""", unsafe_allow_html=True)


# ---------------- METRICS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Assistant Status", "Online", "Ready")

with col2:
    st.metric(
        "Commands Processed",
        len(st.session_state.history),
        "Sessions"
    )

with col3:
    st.metric("Voice Engine", "Zira", "Active")


# ---------------- MICROPHONE SECTION ----------------
st.markdown(
    '<div class="section-heading">🎙️ Voice Control Center</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="mic-panel">
    <div class="mic-icon">🎧</div>
    <div class="mic-title">Talk to Nova</div>
    <div class="mic-description">
        Press the button below, speak your command, and Nova will respond.
    </div>
</div>
""", unsafe_allow_html=True)

if st.button("🎤  START LISTENING", use_container_width=True):
    with st.spinner("Nova is listening... Speak now!"):
        command = listen()

    if command:
        process_command(command)
        st.success("Command processed successfully!")
    else:
        st.warning("I couldn't recognize your voice. Please try again.")


# ---------------- QUICK COMMANDS ----------------
st.markdown(
    '<div class="section-heading">⚡ Quick Commands</div>',
    unsafe_allow_html=True
)

q1, q2, q3, q4 = st.columns(4)

with q1:
    if st.button("👋 Say Hello", use_container_width=True):
        process_command("hello")

with q2:
    if st.button("🕒 Current Time", use_container_width=True):
        process_command("time")

with q3:
    if st.button("📅 Today's Date", use_container_width=True):
        process_command("date")

with q4:
    if st.button("🤖 About Nova", use_container_width=True):
        process_command("your name")


# ---------------- LIVE RESULTS ----------------
st.markdown(
    '<div class="section-heading">💬 Conversation Console</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:
    st.markdown(f"""
    <div class="panel">
        <div class="panel-label">YOU SAID</div>
        <div class="panel-value">🎙️ {st.session_state.command}</div>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown(f"""
    <div class="panel">
        <div class="panel-label">NOVA RESPONDED</div>
        <div class="panel-value">🤖 {st.session_state.response}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------- ACTIVITY HISTORY ----------------
st.markdown(
    '<div class="section-heading">📊 Recent Activity</div>',
    unsafe_allow_html=True
)

if st.session_state.history:
    for item in st.session_state.history:
        with st.expander(
            f"💬 {item['command']}  •  {item['time']}"
        ):
            st.write("**Nova:**", item["response"])
else:
    st.info("Your conversations will appear here.")


# ---------------- FOOTER ----------------
st.divider()

st.markdown("""
<div style="text-align:center; padding:15px; color:#64748b;">
    <b style="color:#67e8f9;">NOVA AI</b> &nbsp;|&nbsp;
    Designed with Python and Streamlit<br>
    <small>Intelligent • Interactive • Always Learning</small>
</div>
""", unsafe_allow_html=True)
