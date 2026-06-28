import re

def clean_extracted_text(text: str) -> str:
    """Removes extra white spaces, symbols, and cleans text structure."""
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)
    return text.strip()