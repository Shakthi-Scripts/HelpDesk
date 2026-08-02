import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from app.retriever import retrieve

while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    results = retrieve(question)

    if not results:

        print("No documents found.")

        continue

    print("\nRetrieved Documents\n")

    for i, doc in enumerate(results, start=1):

        print("=" * 60)

        print(f"Rank       : {i}")

        print(f"Confidence : {doc['confidence']}")

        print(f"Category   : {doc['category']}")

        print(f"Question   : {doc['question']}")

        print(f"Answer     : {doc['answer']}")