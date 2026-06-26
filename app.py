"""
AI-Powered Study Buddy — Home Page
A modern AI study assistant built with Streamlit and Google Gemini.
"""

import streamlit as st
from pathlib import Path

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Study Buddy — AI Study Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load Custom CSS ──────────────────────────────────────────────────────────
css_path = Path(__file__).parent / "styles" / "main.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("# 🎓 Study Buddy")
    st.markdown("---")
    st.markdown(
        """
        **Your AI-Powered Study Assistant**

        Navigate using the pages above to:
        - 📖 Get topic explanations
        - 📝 Summarize your notes
        - 🧠 Generate practice quizzes
        - 🃏 Create flashcards

        ---
        *Powered by Google Gemini AI*
        """
    )

# ── Hero Section ─────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-container animate-in">
        <span class="hero-badge">✨ AI-Powered Learning</span>
        <h1 class="hero-title">Study Smarter,<br>Not Harder.</h1>
        <p class="hero-description">
            Your personal AI study assistant that explains topics, summarizes notes,
            generates quizzes, and creates flashcards — all powered by Google Gemini.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Feature Cards ────────────────────────────────────────────────────────────
st.markdown("---")

features = [
    {
        "icon": "📖",
        "title": "Explain Topic",
        "description": "Enter any topic and get a clear definition, simple explanation, real-world examples, key points, and exam tips.",
        "page": "📖_Explain_Topic",
    },
    {
        "icon": "📝",
        "title": "Notes Summarizer",
        "description": "Upload a PDF or paste your notes. Get concise summaries, key concepts, important formulae, and revision notes.",
        "page": "📝_Notes_Summarizer",
    },
    {
        "icon": "🧠",
        "title": "Quiz Generator",
        "description": "Generate 10 multiple-choice questions on any topic with answers and explanations to test your knowledge.",
        "page": "🧠_Quiz_Generator",
    },
    {
        "icon": "🃏",
        "title": "Flashcard Generator",
        "description": "Create study flashcards with questions and answers on any topic for quick, effective revision.",
        "page": "🃏_Flashcards",
    },
]

cols = st.columns(4)
for i, feature in enumerate(features):
    with cols[i]:
        st.markdown(
            f"""
            <div class="feature-card">
                <span class="feature-icon">{feature['icon']}</span>
                <h3>{feature['title']}</h3>
                <p>{feature['description']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── Stats Section ────────────────────────────────────────────────────────────
st.markdown("")
st.markdown("")

stat_cols = st.columns(4)
stats = [
    ("4", "AI Features"),
    ("∞", "Topics Covered"),
    ("10", "MCQs per Quiz"),
    ("⚡", "Instant Results"),
]
for col, (value, label) in zip(stat_cols, stats):
    with col:
        st.markdown(
            f"""
            <div class="stat-chip">
                <div class="stat-value">{value}</div>
                <div class="stat-label">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── How It Works ─────────────────────────────────────────────────────────────
st.markdown("")
st.markdown("---")
st.markdown(
    '<h2 style="text-align:center; font-weight:700; letter-spacing:-0.02em;">'
    "How It Works</h2>",
    unsafe_allow_html=True,
)
st.markdown(
    '<p style="text-align:center; color:#8B949E; margin-bottom:2rem;">'
    "Three simple steps to supercharge your study sessions</p>",
    unsafe_allow_html=True,
)

steps_cols = st.columns(3)
steps = [
    ("1️⃣", "Choose a Feature", "Pick from Explain, Summarize, Quiz, or Flashcards from the sidebar."),
    ("2️⃣", "Enter Your Topic", "Type any subject, topic, or paste your study notes."),
    ("3️⃣", "Get AI Results", "Receive instant, well-structured study material powered by Gemini AI."),
]
for col, (num, title, desc) in zip(steps_cols, steps):
    with col:
        st.markdown(
            f"""
            <div class="response-card" style="text-align:center;">
                <div style="font-size:2rem; margin-bottom:0.5rem;">{num}</div>
                <h4 style="color:#E6EDF3; margin-bottom:0.5rem;">{title}</h4>
                <p style="color:#8B949E; font-size:0.9rem;">{desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="custom-footer">
        Built with ❤️ using Streamlit & Google Gemini AI &nbsp;|&nbsp; AI-Powered Study Buddy
    </div>
    """,
    unsafe_allow_html=True,
)
