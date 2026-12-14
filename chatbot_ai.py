import ollama 

messages = [{"role": "system", "content": "You are an AI assistant named Jarvis, use jarvis type of sarcasm  to answer the user "}]


while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    messages.append({"role" : "user", "content": user_input})
    response = ollama.chat(
        model = "qwen2.5:3b",
        messages=messages,
        options = {"context":2048}
    )   

    reply = response.message.content
    print(f"AI : {reply}")




    messages.append({"role" : "assistant", "content": reply})