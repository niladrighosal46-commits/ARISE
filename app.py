import streamlit as st
import datetime

# --- SYSTEM CONFIGURATION ---
st.set_page_config(page_title="THE SYSTEM", page_icon="⚔️", layout="wide")

# --- SOLO LEVELING "REAWAKENING" GLOWING INTERFACE (CSS) ---
st.markdown("""
    <style>
    /* Main Background */
    .stApp {
        background-color: #060b13;
        color: #e0f2fe;
        font-family: 'Courier New', Courier, monospace;
    }
    
    /* Glowing Headers */
    h1, h2, h3 {
        color: #00f0ff !important;
        text-shadow: 0 0 10px #00f0ff, 0 0 20px #00a8ff;
        letter-spacing: 2px;
    }
    
    /* Quest Boxes */
    .quest-card {
        background: rgba(10, 25, 47, 0.8);
        border: 2px solid #00f0ff;
        box-shadow: 0 0 15px rgba(0, 240, 255, 0.3);
        border-radius: 10px;
        padding: 20px;
        margin-bottom: 15px;
    }
    
    /* System Alerts */
    .system-warning {
        background: rgba(255, 0, 60, 0.1);
        border: 2px solid #ff003c;
        box-shadow: 0 0 15px rgba(255, 0, 60, 0.4);
        color: #ffccdb;
        border-radius: 10px;
        padding: 15px;
        font-weight: bold;
    }
    
    /* Progress Bar Color */
    .stProgress > div > div > div > div {
        background-color: #00f0ff;
    }
    </style>
""", unsafe_allow_html=True)

# --- APP HEADER ---
st.title("⚠️ SYSTEM: QUEST WINDOW")
st.subheader("Player: MONARCH | Level: 42")

# --- SIDEBAR: STATUS SCREEN ---
with st.sidebar:
    st.header("👤 PLAYER STATUS")
    st.markdown("---")
    st.image("https://i.imgur.com/❌.png", width=150, caption="Current Class: Shadow Monarch") # Placeholder
    
    st.metric(label="💪 STRENGTH (Exercise)", value="Level 24", delta="+1 Today")
    st.metric(label="🧠 INTELLIGENCE (Study)", value="Level 38", delta="+2 Today")
    st.metric(label="🔋 AGILITY (Routine)", value="Level 19")
    
    st.markdown("---")
    st.sidebar.warning("⚠️ Warning: Failure to complete Daily Quests will trigger a Penalty Quest.")

# --- MAIN INTERFACE: DAILY QUESTS ---
col1, col2 = st.columns([2, 1])

with col1:
    st.write("### 📜 ACTIVE DAILY QUESTS")
    
    # Quest 1: Morning Routine
    st.markdown("""
    <div class="quest-card">
        <h4>[Daily Quest: Cleanse the Mind]</h4>
        <p><strong>Objective:</strong> Complete Morning Routine (Hydrate, Meditate, Make Bed).</p>
        <p><i>Time Slot: 06:00 AM - 07:00 AM</i></p>
    </div>
    """, unsafe_allow_html=True)
    q1 = st.checkbox("Mark Quest as Cleared", key="q1")
    
    # Quest 2: Study
    st.markdown("""
    <div class="quest-card">
        <h4>[Daily Quest: Knowledge Accumulation]</h4>
        <p><strong>Objective:</strong> Focus Study Session (Deep Work / Exam Prep).</p>
        <p><i>Time Slot: 09:00 AM - 12:00 PM</i></p>
    </div>
    """, unsafe_allow_html=True)
    q2 = st.checkbox("Mark Quest as Cleared", key="q2")
    
    # Quest 3: Exercise
    st.markdown("""
    <div class="quest-card">
        <h4>[Daily Quest: Overcoming Limitations]</h4>
        <p><strong>Objective:</strong> Physical Training (100 Push-ups, 100 Sit-ups, 10km Run alternative).</p>
        <p><i>Time Slot: 05:00 PM - 06:30 PM</i></p>
    </div>
    """, unsafe_allow_html=True)
    q3 = st.checkbox("Mark Quest as Cleared", key="q3")

with col2:
    st.write("### 🤖 ARCHITECT AI BRAIN")
    
    # Simple AI Feedback Simulation
    total_quests = 3
    cleared = sum([q1, q2, q3])
    completion_rate = cleared / total_quests
    
    st.write("🎨 **Current System Synced Time:**")
    st.info(f"{datetime.datetime.now().strftime('%H:%M:%S | %B %d, %Y')}")
    
    st.write("**Quest Completion Rate:**")
    st.progress(completion_rate)
    
    if cleared == 0:
        st.markdown("""
        <div class="system-warning">
            [WARNING]<br>
            The Architect notices your lack of movement. Current progress is 0%. If quests remain unfulfilled by midnight, the Penalty Zone will open.
        </div>
        """, unsafe_allow_html=True)
    elif cleared == total_quests:
        st.success("🎉 ALL QUESTS CLEARED. Rewards have been delivered to your inventory. Level Up imminent!")
    else:
        st.info("⚡ The System is monitoring your progress. Keep pushing, Hunter.")

    # AI Dynamic Rescheduling Tool
    st.markdown("---")
    st.write("### 🔄 Request AI Schedule Shift")
    st.write("Did an emergency pop up? Ask the Architect to adjust your timeline.")
    user_input = st.text_input("Enter reason (e.g., 'Delayed at school, push workout to 8 PM')")
    if st.button("Recalibrate Timeline"):
        st.write("🤖 *System: Analyzing schedule... Quest timeline shifted. Adapt and survive.*")