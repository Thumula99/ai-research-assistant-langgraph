from pathlib import Path
import re
import requests
import fitz  # PyMuPDF


PAPER_DIR = Path("data/papers")
PAPER_DIR.mkdir(parents=True, exist_ok=True)


def _safe_filename(text: str) -> str:
    text = re.sub(r"[^a-zA-Z0-9_-]+", "_", text)
    return text[:80].strip("_")


def download_pdf(pdf_url: str, title: str) -> Path | None:
    """
    Downloads a paper PDF into data/papers/.
    """
    if not pdf_url:
        return None

    filename = _safe_filename(title) + ".pdf"
    path = PAPER_DIR / filename

    if path.exists():
        return path

    response = requests.get(
        pdf_url,
        timeout=60,
        headers={"User-Agent": "student-langgraph-research-assistant/0.1"},
    )
    response.raise_for_status()

    path.write_bytes(response.content)
    return path


def extract_pdf_text(pdf_path: Path, max_pages: int = 4) -> str:
    """
    Extracts text from the first few pages of a PDF.
    Keeping pages low helps reduce token usage.
    """
    if pdf_path is None or not pdf_path.exists():
        return ""

    doc = fitz.open(pdf_path)
    page_texts = []

    for page_index in range(min(max_pages, len(doc))):
        page = doc[page_index]
        page_texts.append(page.get_text())

    text = "\n".join(page_texts)
    return " ".join(text.split())
