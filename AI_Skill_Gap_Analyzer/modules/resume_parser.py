from pypdf import PdfReader

def extract_text_from_pdf(pdf_path):
    """Extract selectable text from a PDF. Scanned image-only PDFs need OCR."""
    reader = PdfReader(pdf_path)
    text_parts = []
    for page in reader.pages:
        text_parts.append(page.extract_text() or "")
    text = "\n".join(text_parts).strip()
    if not text:
        raise ValueError("No readable text was found. The PDF may be scanned; use a text-based PDF.")
    return text
