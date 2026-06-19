# test_ingest.py

from src.ingest import load_pdf

pages = load_pdf("data/sample.pdf")

print(len(pages))

print(pages[0]["text"][:500])