from src.ingest import load_documents, chunk_text

pages = load_documents()

chunks = []

for page in pages:
    page_chunks = chunk_text(page["text"])

    for chunk in page_chunks:
        chunks.append({
            "text": chunk,
            "source": page["source"],
            "page": page["page"]
        })

print(f"Total Pages: {len(pages)}")
print(f"Total Chunks: {len(chunks)}")

print("\nFirst Chunk:")
print(chunks[0]["text"][:300])