"""
Notes Summarizer — upload a PDF or paste notes to get AI-generated summaries.
"""

import sys
import streamlit as st
from pathlib import Path

# Ensure project root is on sys.path for helper imports
_project_root = str(Path(__file__).resolve().parents[1])
if _project_root not in sys.path:
    sys.path.insert(0, _project_root)

from gemini_helper import generate_response, is_api_configured
from pdf_helper import extract_text_from_pdf

# Page Config
st.set_page_config(page_title="Notes Summarizer — Study Buddy", page_icon="📝", layout="wide")

css_path = Path(__file__).parents[1] / "styles" / "main.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("# 🎓 Study Buddy")
    st.markdown("---")
    st.markdown("**📝 Notes Summarizer**\n\nUpload a PDF or paste your notes to get concise summaries and key concepts.")

# Header
st.markdown('<h1 class="page-title">📝 Notes Summarizer</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="page-subtitle">Upload a PDF or paste your notes — get summaries, key concepts, formulae, and revision notes.</p>',
    unsafe_allow_html=True,
)

# API Check
if not is_api_configured():
    st.error("⚠️ Gemini API key not found. Please add your key to the `.env` file. See `.env.example` for reference.")
    st.stop()

# Initialize session state for PDF text persistence across tab switches
if "pdf_notes_text" not in st.session_state:
    st.session_state.pdf_notes_text = ""

# Input Tabs
tab_pdf, tab_paste = st.tabs(["📄 Upload PDF", "📋 Paste Notes"])

with tab_pdf:
    uploaded_file = st.file_uploader(
        "Upload your study notes (PDF)",
        type=["pdf"],
        help="Upload a PDF file containing your study notes.",
    )
    if uploaded_file is not None:
        with st.spinner("📄 Extracting text from PDF…"):
            try:
                extracted = extract_text_from_pdf(uploaded_file)
                if not extracted.strip():
                    st.warning("The PDF appears to have no extractable text. Try pasting your notes instead.")
                    st.session_state.pdf_notes_text = ""
                else:
                    st.session_state.pdf_notes_text = extracted
                    st.success(f"✅ Extracted {len(extracted):,} characters from {uploaded_file.name}")
            except RuntimeError as e:
                st.error(f"❌ {e}")
    else:
        # Clear PDF text if no file is uploaded (user removed the file)
        st.session_state.pdf_notes_text = ""

with tab_paste:
    pasted = st.text_area(
        "Paste your notes here",
        height=250,
        placeholder="Paste your study notes, lecture content, or any text you want summarized…",
    )

# Determine which text to use: pasted text takes priority if non-empty
notes_text = pasted.strip() if pasted.strip() else st.session_state.pdf_notes_text

# Generate
generate_btn = st.button("✨ Summarize Notes", use_container_width=True)

if generate_btn:
    if not notes_text.strip():
        st.warning("Please upload a PDF or paste your notes first.")
    else:
        # Truncate very long notes to stay within reasonable token limits
        max_chars = 30000
        if len(notes_text) > max_chars:
            notes_text = notes_text[:max_chars]
            st.info(f"ℹ️ Notes were trimmed to {max_chars:,} characters for processing.")

        prompt = f"""You are an expert study assistant. Summarize the following study notes in a structured, student-friendly format.

NOTES:
\"\"\"
{notes_text}
\"\"\"

Provide your response in EXACTLY this format using markdown:

## 📋 Summary
Write a clear, concise summary of the main content (150-300 words).

## 🔑 Key Concepts
List the most important concepts as bullet points (5-8 items). Each should be a concept name followed by a brief explanation.

## 📐 Important Formulae / Definitions
List any important formulae, equations, or critical definitions found in the notes. If none apply, write "No specific formulae found in these notes."

## 📖 Revision Notes
Create quick revision bullet points (8-12 items) — short, memorizable statements a student can review before an exam.

Keep everything clear and student-friendly."""

        with st.spinner("🤖 Summarizing your notes…"):
            try:
                response = generate_response(prompt)
            except RuntimeError as e:
                st.error(f"❌ {e}")
                st.stop()

        # Display
        st.markdown("---")
        st.markdown(
            '<div class="response-card animate-in">'
            '<span class="card-label">AI Summary</span>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown(response)

        # Download
        st.download_button(
            label="📥 Download Summary",
            data=response,
            file_name="notes_summary.md",
            mime="text/markdown",
        )

# Footer
st.markdown(
    '<div class="custom-footer">AI-Powered Study Buddy &nbsp;|&nbsp; Notes Summarizer</div>',
    unsafe_allow_html=True,
)
