# test_ingest.py

from src.ingest import load_pdf

pages = load_pdf("data/AI.pdf")

print(len(pages))

print(pages[0]["text"][:500])