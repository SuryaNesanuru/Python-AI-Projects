import PyPDF2

def extract_text_from_pdf(pdf_file) -> str:
    """Extracts text from a PDF file object."""
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text
