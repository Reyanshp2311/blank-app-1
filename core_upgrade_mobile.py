import streamlit as st
import matplotlib.pyplot as plt
import json
import os
from datetime import date

# --------------------------------------------------
# MOBILE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Core Upgrade – Mobile Edition",
    page_icon="🚀",
    layout="wide"
)

DATA_FILE = "progress.json"

# --------------------------------------------------
# MOBILE CSS (ANDROID OPTIMIZED)
# --------------------------------------------------
st.markdown("""
<style>
html, body, [class*="css"]  {
    font-family: 'Segoe UI', sans-serif;
}

body {
    background: radial-gradient(circle at top, #2b1055, #0b0223);
    color: white;
}

.main {
    padding: 10px;
}

h1, h2, h3 {
    text-align: center;
}

.stButton button {
    background: linear-gradient(90deg, #7f5bff, #a084ff);
    color: white;
    border-radius: 30px;
    height: 55px;
    font-size: 18px;
    border: none;
    width: 100%;
    margin-top: 10px;
}

.stProgress > div > div {
    background-color: #a084ff;
}

.block-container {
    padding-top: 1rem;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

if "xp" not in st.session_state:
    st.session_state.xp = 0

if "survey_scores" not in st.session_state:
    st.session_state.survey_scores = {}

# --------------------------------------------------
# RANK SYSTEM
# --------------------------------------------------
RANKS = [
    ("Bronze", 150),
    ("Silver", 500),
    ("Gold", 1200),
    ("Pro", 2500),
    ("Elite", 5000),
    ("Prime", 9000),
    ("Titan", 15000)
]

def get_rank(xp):
    current = "Beginner"
    next_rank = "Bronze"
    next_xp = 150

    for rank, req in RANKS:
        if xp >= req:
            current = rank
        else:
            next_rank = rank
            next_xp = req
            break
    else:
        next_rank = "Max"
        next_xp = RANKS[-1][1]

    return current, next_rank, next_xp

# --------------------------------------------------
# SURVEY DATA
# --------------------------------------------------
SURVEY = {
    "Skincare & Appearance": 4,
    "Confidence & Posture": 4,
    "Physical Health & Fitness": 5,
    "Nutrition & Lifestyle": 5,
    "Habits & Discipline": 5,
    "Skills Learning": 3,
    "Values & Character": 4
}

# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------
def home():
    st.markdown("## 🚀 Core Upgrade – Mobile Edition")
    st.markdown("### Transform Yourself in 30 Days+")
    st.markdown("---")
    if st.button("Start Your Upgrade"):
        st.session_state.page = "survey"

# --------------------------------------------------
# SURVEY PAGE
# --------------------------------------------------
def survey():
    st.markdown("## 📊 Daily Self-Analysis Survey")
    st.markdown("Rate yourself from 1 (Low) to 5 (High)")

    results = {}

    for section, count in SURVEY.items():
        st.markdown(f"### {section}")
        scores = []
        for i in range(count):
            score = st.slider(f"{section} - Q{i+1}", 1, 5, 3)
            scores.append(score)
        results[section] = round(sum(scores) / len(scores), 2)

    if st.button("Analyze & Continue"):
        st.session_state.survey_scores = results
        st.session_state.page = "analysis"

# --------------------------------------------------
# ANALYSIS PAGE
# --------------------------------------------------
def analysis():
    st.markdown("## 📈 Your Performance Overview")

    labels = list(st.session_state.survey_scores.keys())
    values = list(st.session_state.survey_scores.values())

    fig, ax = plt.subplots(figsize=(5,4))
    ax.barh(labels, values)
    ax.set_xlim(0, 5)
    ax.set_xlabel("Score")

    st.pyplot(fig)

    if st.button("Generate Routine"):
        st.session_state.page = "routine"

# --------------------------------------------------
# ROUTINE PAGE
# --------------------------------------------------
def routine():
    st.markdown("## 🧠 Your Personalized Routine")

    tasks = []
    for area, score in st.session_state.survey_scores.items():
        if score < 3:
            tasks.append(f"Focus on improving {area}")
        else:
            tasks.append(f"Maintain strength in {area}")

    completed = st.multiselect("Today's Focus Areas", tasks)

    if st.button("Mark Day Completed"):
        st.session_state.xp += 20
        st.success("+20 XP Earned!")

    current, next_rank, next_xp = get_rank(st.session_state.xp)

    st.markdown("---")
    st.markdown("## 🏆 Level Progress")
    st.write(f"Current Rank: **{current}**")
    st.write(f"XP: **{st.session_state.xp}**")

    if next_rank != "Max":
        st.write(f"Next Rank: {next_rank} ({next_xp} XP)")
        st.progress(min(st.session_state.xp / next_xp, 1.0))
    else:
        st.success("🔥 You have reached TITAN Level!")

# --------------------------------------------------
# ROUTER
# --------------------------------------------------
if st.session_state.page == "home":
    home()
elif st.session_state.page == "survey":
    survey()
elif st.session_state.page == "analysis":
    analysis()
elif st.session_state.page == "routine":
    routine()
