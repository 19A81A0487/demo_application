"""
Healthcare Chatbot - FastAPI Backend
Uses the free Groq API with open-source Llama 3.3 model.
Free API key required from https://console.groq.com (no credit card needed).
"""

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Healthcare Chatbot API", version="2.0.0")

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


# ---------------------------------------------------------------------------
# Groq Free API - Open-Source Llama 3.3 Model
# Get your FREE API key at: https://console.groq.com/keys (no credit card)
# ---------------------------------------------------------------------------
GROQ_API_KEY = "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"
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = (
    "You are HealthBot, a friendly and knowledgeable healthcare assistant. "
    "You provide helpful, accurate, and easy-to-understand health information "
    "about ANY symptom, condition, disease, medication, or wellness topic. "
    "Always remind users to consult a qualified healthcare professional for "
    "proper medical advice. Keep responses concise but informative (3-5 sentences). "
    "If the question is not health-related, politely redirect to health topics. "
    "If someone greets you, greet them back warmly and let them know you can help with any health question."
)


async def ask_ai_model(user_message: str) -> str:
    """
    Send the user question to the free Groq API using the
    open-source Llama 3.3 70B model. Responds dynamically to ANY question.
    """
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
        "max_tokens": 400,
        "temperature": 0.7,
    }

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(GROQ_API_URL, json=payload, headers=headers)

            if response.status_code == 200:
                data = response.json()
                reply = data["choices"][0]["message"]["content"].strip()
                if reply:
                    return reply

            if response.status_code == 401:
                return (
                    "API key is not configured. Please add your free Groq API key "
                    "in main.py. Get one free at https://console.groq.com/keys"
                )

            if response.status_code == 429:
                return (
                    "Too many requests. The free tier has rate limits. "
                    "Please wait a moment and try again."
                )

            return (
                "I am having trouble processing your request right now. "
                "Please try again in a moment."
            )
    except Exception:
        return (
            "I am currently unable to connect to the AI service. "
            "Please check your internet connection and try again. "
            "For urgent health concerns, please contact a healthcare professional."
        )


# ---------------------------------------------------------------------------
# API Endpoints
# ---------------------------------------------------------------------------

@app.get("/")
async def root():
    return {"status": "ok", "message": "Healthcare Chatbot API is running"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a user message and return an AI-generated healthcare response.
    Dynamically responds to ANY health symptom or question.
    """
    reply = await ask_ai_model(request.message)
    return ChatResponse(reply=reply)
