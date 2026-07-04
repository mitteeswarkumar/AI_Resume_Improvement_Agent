"""
pdf_reader.py

This file handles extracting text from an uploaded PDF resume.
We use the "pypdf" library because it is simple and beginner-friendly.
"""

from pypdf import PdfReader


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from an uploaded PDF file (Streamlit file uploader object).

    Parameters:
        uploaded_file: The file object returned by st.file_uploader()

    Returns:
        A string containing all the text found in the PDF.
        Returns an empty string if no text could be extracted.
    """
    try:
        reader = PdfReader(uploaded_file)
        extracted_text = ""

        # Loop through every page and collect the text
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                extracted_text += page_text + "\n"

        return extracted_text.strip()

    except Exception as error:
        # If something goes wrong (corrupted PDF, scanned image PDF, etc.)
        # we return an empty string so the app can show a friendly error.
        print(f"Error reading PDF: {error}")
        return ""
