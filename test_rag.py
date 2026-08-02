from rag import retrieve

query = input("Ask a question: ")

results = retrieve(query)

print("\nTop Matches\n")

for i, result in enumerate(results, start=1):

    print("=" * 50)

    print(f"Rank: {i}")

    print(f"Similarity: {result['similarity']:.4f}")

    print(f"Question: {result['question']}")

    print(f"Category: {result['category']}")

    print(f"Answer: {result['answer']}")