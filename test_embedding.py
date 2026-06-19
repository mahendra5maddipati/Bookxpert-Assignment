from ollama import embeddings

response = embeddings(
    model="nomic-embed-text",
    prompt="Artificial Intelligence"
)

print(len(response["embedding"]))