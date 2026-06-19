from src.ingest import load_documents

pages = load_documents()

print(f"Total Pages Loaded: {len(pages)}")

print("\nFirst Document:")
print(pages[0]["source"])

print("\nFirst 200 Characters:")
print(pages[0]["text"][:200])