# src/file_loader.py

from typing import Optional
from PyPDF2 import PdfReader


def read_uploaded_file(uploaded_file) -> str:
    """
    Read text from an uploaded Streamlit file (.txt or .pdf).
    Returns plain text.
    """
    if uploaded_file is None:
        return ""

    filename = uploaded_file.name.lower()

    if filename.endswith(".txt"):
        
        raw = uploaded_file.read()
        try:
            return raw.decode("utf-8")
        except UnicodeDecodeError:
            
            return raw.decode("latin-1", errors="ignore")

    if filename.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        texts = []
        for page in reader.pages:
            try:
                t = page.extract_text()
            except Exception:
                t = ""
            if t:
                texts.append(t)
        return "\n\n".join(texts)

    
    return ""
