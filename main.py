from src.query import query_rag


def main():
    print("=" * 60)
    print("📚 Document Q&A Bot")
    print("Type 'exit' to quit")
    print("=" * 60)

    while True:

        question = input("\nAsk a question: ")

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        try:
            result = query_rag(question)

            print("\n" + "=" * 60)
            print("ANSWER")
            print("=" * 60)

            print(result["answer"])

            print("\n" + "=" * 60)
            print("CITATIONS")
            print("=" * 60)

            if result["citations"]:
                for citation in result["citations"]:
                    print(f"- {citation}")
            else:
                print("No citations found.")

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()