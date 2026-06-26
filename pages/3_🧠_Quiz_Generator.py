"""
Quiz Generator — generate 10 MCQs on any topic with answers and explanations.
"""

import sys
import streamlit as st
from pathlib import Path

# Ensure project root is on sys.path for helper imports
_project_root = str(Path(__file__).resolve().parents[1])
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

from gemini_helper import generate_response, is_api_configured

# Page Config
st.set_page_config(page_title="Quiz Generator — Study Buddy", page_icon="🧠", layout="wide")

css_path = Path(__file__).parents[1] / "styles" / "main.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🎓 Study Buddy")
    st.markdown("---")
    st.markdown("**🧠 Quiz Generator**\n\nGenerate 10 MCQs on any topic to test your understanding.")

# Header
st.markdown('<h1 class="page-title">🧠 Quiz Generator</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">Enter a topic to generate 10 multiple-choice questions with answers and explanations.</p>',
    unsafe_allow_html=True,
)

# API Check
if not is_api_configured():
    st.error("⚠️ Gemini API key not found. Please add your key to the `.env` file. See `.env.example` for reference.")
    st.stop()

# Input
topic = st.text_input(
    "Enter a topic for the quiz",
    placeholder="e.g., Cell Biology, Data Structures, World War II, Thermodynamics…",
)

col1, col2 = st.columns([3, 1])
with col1:
    difficulty = st.selectbox("Difficulty Level", ["Easy", "Medium", "Hard"], index=1)
with col2:
    st.markdown("")  # spacing

generate_btn = st.button("✨ Generate Quiz", use_container_width=True)

# Generate
if generate_btn:
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        prompt = f"""You are an expert quiz creator. Generate exactly 10 multiple-choice questions on the following topic.

Topic: {topic}
Difficulty: {difficulty}

For EACH question, provide EXACTLY this format (use this format strictly for all 10 questions):

### Question [number]
[Question text]

**A)** [Option A]
**B)** [Option B]
**C)** [Option C]
**D)** [Option D]

**✅ Correct Answer:** [Letter]) [Answer text]

**💡 Explanation:** [Brief explanation of why this is correct]

---

Make sure:
- Questions are clear and unambiguous
- All four options are plausible
- Questions cover different aspects of the topic
- Explanations are brief but helpful
- Difficulty matches the level: {difficulty}"""

        with st.spinner("🤖 Creating your quiz…"):
            try:
                response = generate_response(prompt)
            except RuntimeError as e:
                st.error(f"❌ {e}")
                st.stop()

        # Display
        st.markdown("---")
        st.markdown(
            f"""
            <div class="response-card animate-in" style="margin-bottom: 1.5rem;">
                <span class="card-label">Quiz — {topic} ({difficulty})</span>
                <div style="color: #8B949E; font-size: 0.9rem; margin-top: 0.5rem;">
                    10 Multiple Choice Questions &nbsp;•&nbsp; Scroll down to see all questions
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Show questions
        st.markdown(response)

        # Download
        st.markdown("")
        st.download_button(
            label="📥 Download Quiz",
            data=response,
            file_name=f"{topic.replace(' ', '_')}_quiz.md",
            mime="text/markdown",
        )

# Footer
st.markdown(
    '<div class="custom-footer">AI-Powered Study Buddy &nbsp;|&nbsp; Quiz Generator</div>',
    unsafe_allow_html=True,
)
