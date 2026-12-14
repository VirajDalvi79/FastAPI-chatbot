import ollama 
from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

class UserMessage(BaseModel):
    message : str 

@app.get("/")
def home():
    return {"status" : "jarvis is online "}

@app.post("/chat")
def ask_jarvis(data : UserMessage):
    response = ollama.chat(
        model = "qwen2.5:3b",
        messages = [{"role": "system", "content" : "u are jarvis a petty ai assistant "},
                    {"role" : "user", "content": data.message}],
        options = {"num_ctx":2048, "temprature": 0.1}            


    ) 
    return {"jarvis" : response.message.content}
