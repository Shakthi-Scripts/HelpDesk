from data.generator import generate_answer

while True:

    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = generate_answer(question)

    print("\nAI Response:\n")
    print(answer)