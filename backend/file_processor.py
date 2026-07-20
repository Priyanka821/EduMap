"""
Extracts plain text from uploaded documents (PDF, DOCX, TXT, CSV, Excel)
so it can be fed into LangChain as context for the chatbot.
"""
import io
import pandas as pd
from PyPDF2 import PdfReader
import docx


def extract_text_from_pdf(file_bytes: bytes) -> str:
    reader = PdfReader(io.BytesIO(file_bytes))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def extract_text_from_docx(file_bytes: bytes) -> str:
    document = docx.Document(io.BytesIO(file_bytes))
    return "\n".join(p.text for p in document.paragraphs)


def extract_text_from_txt(file_bytes: bytes) -> str:
    return file_bytes.decode("utf-8", errors="ignore")


def extract_text_from_csv(file_bytes: bytes) -> str:
    df = pd.read_csv(io.BytesIO(file_bytes))
    return df.to_string(index=False)


def extract_text_from_excel(file_bytes: bytes) -> str:
    df = pd.read_excel(io.BytesIO(file_bytes))
    return df.to_string(index=False)


EXTRACTORS = {
    "pdf": extract_text_from_pdf,
    "docx": extract_text_from_docx,
    "txt": extract_text_from_txt,
    "csv": extract_text_from_csv,
    "xlsx": extract_text_from_excel,
    "xls": extract_text_from_excel,
}


def extract_text(filename: str, file_bytes: bytes, max_chars: int = 12000) -> str:
    """Route to the correct extractor based on file extension and truncate
    the result so it fits comfortably inside an LLM prompt."""
    ext = filename.rsplit(".", 1)[-1].lower()
    extractor = EXTRACTORS.get(ext)
    if not extractor:
        raise ValueError(f"Unsupported file type: .{ext}")

    text = extractor(file_bytes)
    return text[:max_chars]
