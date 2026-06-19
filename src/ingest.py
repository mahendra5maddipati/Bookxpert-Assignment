from pypdf import PdfReader
import os

def load_pdf(file_path):
    pages = []

    reader = PdfReader(file_path)

    for page_num, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:

            pages.append({
                "text": text.strip(),
                "source": os.path.basename(file_path),
                "page": page_num
            })

    return pages

from docx import Document

def load_docx(file_path):

    doc = Document(file_path)

    text = "\n".join(
        para.text
        for para in doc.paragraphs
    )

    return [{
        "text": text,
        "source": file_path.split("\\")[-1],
        "page": 1
    }]

def load_txt(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as f:

        text = f.read()

    return [{
        "text": text,
        "source": file_path.split("\\")[-1],
        "page": 1
    }]

def chunk_text(
    text,
    chunk_size=1000,
    overlap=200
):
    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(
            text[start:end]
        )

        start += chunk_size - overlap

    return chunks