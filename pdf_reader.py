import pdfplumber


def extract_text(pdf_path: str) -> str:
    """Extract and normalize text from a PDF file."""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            pages = [page.extract_text() or "" for page in pdf.pages]
        text = "\n".join(pages)
        # Normalize whitespace
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return "\n".join(lines)
    except FileNotFoundError:
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    except Exception as e:
        raise RuntimeError(f"Failed to read PDF: {e}")
