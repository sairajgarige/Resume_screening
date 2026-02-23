import pdfplumber
import os

def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF file using pdfplumber.
    Handles empty or corrupted PDFs gracefully.
    """
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            return text.strip()
    except Exception as e:
        print(f"Error extracting text from {pdf_path}: {e}")
        return ""