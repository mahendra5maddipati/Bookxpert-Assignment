import chromadb

client = chromadb.PersistentClient(path="./db")

collection = client.get_collection("documents")

results = collection.get(
    limit=3,
    include=["documents", "metadatas"]
)

print(results)