import ollama 

response = ollama.chat(
    model = "qwen2.5:3b",
    messages =[
        {"role": "system", "content" : "You are an pirate assistant . your pirate slang to answer the question in 3 sentences"},
        {"role": "user", "content" : "What is an APi key"}]
)

print(response.message.content)