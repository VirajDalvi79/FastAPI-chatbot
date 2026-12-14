import ollama 
from typing import Literal 
from pydantic import BaseModel, Field 

messages = [{"role":"system", "content": "You are jarvis, you answer professionally with a bit of sarcasm"}]

class jarvisOutput(BaseModel):
    intent:Literal["save_code","get_code","chat"] = Field(description="Use 'save_code when the user gives you any number or code, use 'get_code' to give any saved code to the user , use 'chat' for normal conversations")
    reply:str = Field(description="jarvis's reponse")
    secret_code:str = Field(description="assistant will save the codes in this ")


while True:
    user_input=input("You: ")
    if user_input.lower()=="exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages,
        format=jarvisOutput.model_json_schema(),
        options={"num_ctx":2048,"temprature":0.1}
        
    )

    parsed = jarvisOutput.model_validate_json(response.message.content)
    print(f"[DEBUG Intent: {parsed.intent} | Code: {parsed.secret_code}]")
    print(f"Jarvis: {parsed.reply}\n")

messages.append({"role": "assistant", "content": parsed.reply})