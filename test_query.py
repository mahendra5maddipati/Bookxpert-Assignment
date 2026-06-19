from src.query import query_rag

result = query_rag(
    "What is Artificial Intelligence?"
)

print("\nANSWER:")
print(result["answer"])

print("\nCITATIONS:")
for citation in result["citations"]:
    print(citation)