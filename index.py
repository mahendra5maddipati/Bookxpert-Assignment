from src.ingest import load_documents, chunk_text
from src.vector_store import index_chunks

pages = load_documents()

chunks = []

for page in pages:

    for chunk in chunk_text(page["text"]):

        chunks.append({
            "text": chunk,
            "source": page["source"],
            "page": page["page"]
        })

print("Chunks:", len(chunks))

# TEST FIRST

# chunks = chunks[:100]

index_chunks(chunks)