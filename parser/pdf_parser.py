from pypdf import PdfReader

def extract_text_from_pdf(pdf_file_path: str) -> str:
    """Reads a PDF file and extracts raw text contents."""
    reader = PdfReader(pdf_file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text