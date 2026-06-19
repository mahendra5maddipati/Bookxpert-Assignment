import chromadb
from ollama import embeddings

client = chromadb.PersistentClient(path="./db")

collection = client.get_or_create_collection(
    name="documents"
)

def get_embedding(text):
    response = embeddings(
        model="nomic-embed-text",
        prompt=text
    )

    return response["embedding"]

def index_chunks(chunks):

    ids = []
    docs = []
    vectors = []
    metas = []

    for idx, chunk in enumerate(chunks):

        ids.append(str(idx))

        docs.append(chunk["text"])

        metas.append({
            "source": chunk["source"],
            "page": chunk["page"]
        })

        vectors.append(
            get_embedding(chunk["text"])
        )

        if idx % 100 == 0:
            print(f"Embedded {idx}")

    collection.add(
        ids=ids,
        embeddings=vectors,
        documents=docs,
        metadatas=metas
    )

    print("Indexing Complete")