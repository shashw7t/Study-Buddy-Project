"""
Flashcard Generator — create study flashcards on any topic.
"""

import re
import sys
import streamlit as st
from pathlib import Path

# Ensure project root is on sys.path for helper imports
_project_root = str(Path(__file__).resolve().parents[1])
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

from gemini_helper import generate_response, is_api_configured


def parse_flashcards(text):
    """
    Attempt to parse flashcards from the AI response.
    Returns a list of (question, answer) tuples.
    """
    cards = []

    # More tolerant regex for Q/A pattern (handles variations in bolding and numbering)
    pattern = r"[\*]*Q\d*[\*]*:\s*(.+?)[\n\r]+[\*]*A\d*[\*]*:\s*(.+?)(?=[\n\r]+[\*]*Q|\n---|---|\Z)"
    matches = re.findall(pattern, text, re.DOTALL | re.IGNORECASE)

    for q, a in matches:
        cards.append((q.strip(), a.strip()))

    return cards


# Page Config
st.set_page_config(page_title="Flashcards — Study Buddy", page_icon="🃏", layout="wide")

css_path = Path(__file__).parents[1] / "styles" / "main.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🎓 Study Buddy")
    st.markdown("---")
    st.markdown("**🃏 Flashcards**\n\nGenerate study flashcards on any topic for quick revision.")

# Header
st.markdown('<h1 class="page-title">🃏 Flashcard Generator</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">Enter a topic to generate study flashcards with questions and answers for quick revision.</p>',
    unsafe_allow_html=True,
)

# API Check
if not is_api_configured():
    st.error("⚠️ Gemini API key not found. Please add your key to the `.env` file. See `.env.example` for reference.")
    st.stop()

# Input
topic = st.text_input(
    "Enter a topic for flashcards",
    placeholder="e.g., Organic Chemistry, Python Basics, French Revolution, Linear Algebra…",
)

col1, col2 = st.columns([3, 1])
with col1:
    num_cards = st.slider("Number of flashcards", min_value=5, max_value=20, value=10)
with col2:
    st.markdown("")  # spacing

generate_btn = st.button("✨ Generate Flashcards", use_container_width=True)

# Generate
if generate_btn:
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        prompt = f"""You are an expert study assistant. Create exactly {num_cards} flashcards for the following topic.

Topic: {topic}

For EACH flashcard, provide EXACTLY this format:

**Q[number]:** [Question]
**A[number]:** [Answer — keep it concise but complete, 1-3 sentences]

---

Make sure:
- Questions test important concepts about the topic
- Answers are clear and concise
- Cards cover different aspects of the topic
- Language is student-friendly
- Each card can stand alone as a useful study aid"""

        with st.spinner("🤖 Creating flashcards…"):
            try:
                response = generate_response(prompt)
            except RuntimeError as e:
                st.error(f"❌ {e}")
                st.stop()

        # Parse & Display as interactive expanders
        st.markdown("---")
        st.markdown(
            f"""
            <div class="response-card animate-in" style="margin-bottom: 1.5rem;">
                <span class="card-label">Flashcards — {topic}</span>
                <div style="color: #8B949E; font-size: 0.9rem; margin-top: 0.5rem;">
                    {num_cards} flashcards generated &nbsp;•&nbsp; Click each card to reveal the answer
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Try to parse individual flashcards for interactive display
        cards = parse_flashcards(response)

        if cards:
            for i, (question, answer) in enumerate(cards, 1):
                with st.expander(f"🃏  Card {i}: {question}"):
                    st.markdown(
                        f"""
                        <div class="flashcard">
                            <div class="flashcard-q">Q: {question}</div>
                            <div class="flashcard-a">{answer}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
        else:
            # Fallback: display the raw response if parsing fails
            st.markdown(response)

        # Download
        st.markdown("")
        st.download_button(
            label="📥 Download Flashcards",
            data=response,
            file_name=f"{topic.replace(' ', '_')}_flashcards.md",
            mime="text/markdown",
        )

# Footer
st.markdown(
    '<div class="custom-footer">AI-Powered Study Buddy &nbsp;|&nbsp; Flashcard Generator</div>',
    unsafe_allow_html=True,
)
