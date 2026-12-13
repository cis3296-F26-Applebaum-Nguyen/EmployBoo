from io import BytesIO
from pypdf import PdfReader
from pypdf.errors import PdfReadError

def extract_resume_text(pdf_bytes: bytes) -> str:
    if len(pdf_bytes) > 2 * 1024 * 1024:
        raise ValueError("The PDF must be 2 MB or smaller.")

    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        if reader.is_encrypted:
            raise ValueError("Password-protected PDFs are not supported.")

        text = "\n".join(page.extract_text() or "" for page in reader.pages).strip()
    except PdfReadError as error:
        raise ValueError("Please upload a valid PDF.") from error

    if not text:
        raise ValueError("This PDF has no selectable text.")

    return text