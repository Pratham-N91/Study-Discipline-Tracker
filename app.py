import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Study Companion", layout="wide")

# ---------------- LOAD CSS ----------------
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ---------------- NAVBAR ----------------
col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    if st.button("Home"):
        st.session_state.page = "Home"

with col2:
    if st.button("Dashboard"):
        st.session_state.page = "Dashboard"

with col3:
    if st.button("Tracker"):
        st.session_state.page = "Tracker"

with col4:
    if st.button("Notes"):
        st.session_state.page = "Notes"

with col5:
    if st.button("AI Assistant"):
        st.session_state.page = "AI"

with col6:
    if st.button("Planner"):
        st.session_state.page = "Planner"

# ---------------- PAGES ----------------

# HOME
if st.session_state.page == "Home":
    st.markdown("""
    <div class="center-box">
        <div class="title">Welcome, Nyne</div>
        <div class="subtitle">
            Every great journey begins with a single step.<br>
            Track your progress. Stay consistent. Win.
        </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Let's Begin"):
        st.session_state.page = "Dashboard"

# DASHBOARD
elif st.session_state.page == "Dashboard":
    st.title("Dashboard")
    st.write("Overview of your study progress.")

# TRACKER
elif st.session_state.page == "Tracker":
    st.title("Study Tracker")
    hours = st.number_input("Enter study hours", min_value=0.0)
    if st.button("Save"):
        st.success(f"{hours} hours added!")

# NOTES
elif st.session_state.page == "Notes":
    st.title("Notes")
    note = st.text_area("Write your notes")
    if st.button("Save Note"):
        st.success("Note saved!")

# AI ASSISTANT
elif st.session_state.page == "AI":
    st.title("AI Assistant")
    user_input = st.text_input("Ask something")
    if st.button("Generate"):
        st.write("AI response will appear here (connect Ollama later)")

# PLANNER
elif st.session_state.page == "Planner":
    st.title("Planner")
    task = st.text_input("Add task")
    if st.button("Add"):
        st.success(f"Task '{task}' added!")