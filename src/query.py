import chromadb
from ollama import embeddings, chat

client = chromadb.PersistentClient(path="./db")

collection = client.get_collection("documents")


def get_embedding(text):
    response = embeddings(
        model="nomic-embed-text",
        prompt=text
    )
    return response["embedding"]


def query_rag(question):

    query_embedding = get_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    context = ""
    citations = []

    for doc, meta in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        context += (
            f"\n[Source: {meta['source']}, Page: {meta['page']}]\n"
            f"{doc}\n"
        )

        citations.append(
            f"{meta['source']} (Page {meta['page']})"
        )

    prompt = f"""
You are a document Q&A assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:

I cannot find the answer in the provided documents.

Context:
{context}

Question:
{question}
"""

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "answer": response["message"]["content"],
        "citations": citations
    }