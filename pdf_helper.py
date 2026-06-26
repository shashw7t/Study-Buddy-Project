"""
PDF Helper — extract text from uploaded PDF files using PyPDF2.
"""

import PyPDF2
import io


def extract_text_from_pdf(uploaded_file):
    """
    Read an uploaded Streamlit file and return the extracted text.
    Returns an empty string if the PDF has no readable text.
    """
    try:
        # Reset file pointer in case Streamlit has already read the file
        uploaded_file.seek(0)
        reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
        text_parts = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
        return "\n".join(text_parts)
    except Exception as e:
        raise RuntimeError(f"Could not read PDF: {e}")
