import os
from pypdf import PdfReader
from docx import Document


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


def load_docx(file_path):
    doc = Document(file_path)

    text = "\n".join(
        para.text
        for para in doc.paragraphs
    )

    return [{
        "text": text,
        "source": os.path.basename(file_path),
        "page": 1
    }]


def load_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return [{
        "text": text,
        "source": os.path.basename(file_path),
        "page": 1
    }]


def load_documents(data_folder="data"):
    all_pages = []

    for file in os.listdir(data_folder):
        path = os.path.join(data_folder, file)

        if file.endswith(".pdf"):
            all_pages.extend(load_pdf(path))

        elif file.endswith(".docx"):
            all_pages.extend(load_docx(path))

        elif file.endswith(".txt"):
            all_pages.extend(load_txt(path))

    return all_pages


def chunk_text(text, chunk_size=1000, overlap=200):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunks.append(text[start:end])

        start += chunk_size - overlap

    return chunks