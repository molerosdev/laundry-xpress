from openai import OpenAI

client = OpenAI()

# Simple in-memory conversation store
memory = []

def ask_ai(user_input: str):
    global memory

    # Add user message to memory
    memory.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model="gpt-5-mini",
        input=memory
    )

    answer = response.output_text

    # Store assistant response in memory
    memory.append({"role": "assistant", "content": answer})

    return answer


# Simple loop
if __name__ == "__main__":
    print("AI Memory Chat (type 'exit' to stop)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        reply = ask_ai(user_input)
        print("AI:", reply)