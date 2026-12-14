# J.A.R.V.I.S. — FastAPI Local Chatbot

A lightweight, local AI assistant API built from scratch using **Ollama**, **Pydantic**, and **FastAPI**. Designed to run smoothly on low-RAM hardware (8 GB RAM, integrated graphics) with zero cloud dependencies or paid API keys.

---

## Features

- **Local LLM Inference:** Powered by `qwen2.5:3b` via Ollama with a bounded `2048`-token context window to keep RAM usage low.
- **Stateful Conversation Memory:** Maintains multi-turn context across user and assistant turns.
- **Structured Intent Routing:** Uses Pydantic schemas (`Literal` enums + `Field` constraints) and low-temperature decoding (`0.1`) to classify intents (`chat`, `save_code`, `get_code`) and extract entities deterministically.
- **REST API & Swagger UI:** Exposes `GET /` and `POST /chat` endpoints via FastAPI and Uvicorn with automatic request validation and interactive docs at `/docs`.

---

## Tech Stack

- **Language:** Python 3.10+
- **LLM Runtime:** [Ollama](https://ollama.com/) (`qwen2.5:3b`)
- **Validation:** Pydantic v2
- **API Framework:** FastAPI + Uvicorn

---

## Project Structure

```text
FastAPi-chatbot/
├── hello_ai.py        # Single-turn Ollama inference script
├── chatbot_ai.py      # Stateful terminal chatbot loop
├── router.py          # Pydantic structured intent & entity extractor
├── mini_server.py     # FastAPI HTTP service (GET / and POST /chat)
├── requirements.txt   # Project dependencies
└── .gitignore         # Ignores venv/, __pycache__/, and secrets.json
