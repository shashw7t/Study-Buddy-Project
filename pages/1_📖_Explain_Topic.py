"""
Explain Topic — get a structured AI explanation of any topic.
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
st.set_page_config(page_title="Explain Topic — Study Buddy", page_icon="📖", layout="wide")

css_path = Path(__file__).parents[1] / "styles" / "main.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🎓 Study Buddy")
    st.markdown("---")
    st.markdown("**📖 Explain Topic**\n\nEnter any topic and get a clear, structured explanation powered by AI.")

# Header
st.markdown('<h1 class="page-title">📖 Explain Topic</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">Enter any topic and get a clear explanation with definitions, examples, and exam tips.</p>',
    unsafe_allow_html=True,
)

# API Check
if not is_api_configured():
    st.error("⚠️ Gemini API key not found. Please add your key to the `.env` file. See `.env.example` for reference.")
    st.stop()

# Input
topic = st.text_input(
    "Enter a topic",
    placeholder="e.g., Photosynthesis, Binary Search, Newton's Laws, Supply and Demand…",
)

generate_btn = st.button("✨ Explain This Topic", use_container_width=True)

# Generate
if generate_btn:
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        prompt = f"""You are an expert study assistant. Explain the following topic in a student-friendly way.

Topic: {topic}

Provide your response in EXACTLY this format using markdown:

## 📌 Definition
Give a clear, concise definition.

## 💡 Simple Explanation
Explain the topic in simple words as if teaching a beginner. Use analogies if helpful.

## 🌍 Real-World Example
Give one or two practical real-world examples where this concept applies.

## 📝 Important Points
List 5-6 key points a student must remember, as bullet points.

## 🎯 Exam Tips
Give 3-4 tips on how this topic might appear in exams and how to answer effectively.

Keep the language clear and beginner-friendly. Do not use overly technical jargon without explaining it."""

        with st.spinner("🤖 Generating explanation…"):
            try:
                response = generate_response(prompt)
            except RuntimeError as e:
                st.error(f"❌ {e}")
                st.stop()

        # Display response
        st.markdown("---")
        st.markdown(
            f'<div class="response-card animate-in">'
            f'<span class="card-label">AI Explanation — {topic}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )
        st.markdown(response)

        # Download
        st.download_button(
            label="📥 Download Explanation",
            data=response,
            file_name=f"{topic.replace(' ', '_')}_explanation.md",
            mime="text/markdown",
        )

# Footer
st.markdown(
    '<div class="custom-footer">AI-Powered Study Buddy &nbsp;|&nbsp; Explain Topic</div>',
    unsafe_allow_html=True,
)
