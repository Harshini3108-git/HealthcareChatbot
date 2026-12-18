from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(
    title="Healthcare Chatbot",
    description="A beginner-friendly healthcare information chatbot demo",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


def generate_reply(message: str) -> str:
    """
    Demo response logic.

    This is rule-based sample logic, NOT a Generative AI model.
    Replace this function with your actual NLP/GenAI model integration
    if you have one, and keep the same input/output contract.
    """
    text = message.lower().strip()

    if not text:
        return "Please enter a question."

    emergency_terms = [
        "emergency", "chest pain", "can't breathe",
        "cannot breathe", "unconscious", "severe bleeding",
    ]
    if any(term in text for term in emergency_terms):
        return (
            "This may require urgent medical attention. Contact local "
            "emergency services or go to the nearest emergency department. "
            "Do not rely on this chatbot for emergencies."
        )

    if "fever" in text:
        return (
            "Fever can have many causes. Consider checking your temperature "
            "and contacting a healthcare professional, especially if symptoms "
            "are severe, persistent, or getting worse."
        )

    if "headache" in text:
        return (
            "Headaches can have different causes. If a headache is sudden, "
            "severe, unusual, or comes with other concerning symptoms, seek "
            "medical care."
        )

    if "diet" in text or "healthy food" in text:
        return (
            "A balanced eating pattern often includes vegetables, fruits, "
            "whole grains, and suitable sources of protein. For personal "
            "dietary advice, consult a qualified healthcare professional."
        )

    return (
        "I can share general health information, but I cannot diagnose a "
        "condition or prescribe treatment. Please consult a qualified "
        "healthcare professional about personal symptoms."
    )


@app.get("/", response_class=HTMLResponse)
def home():
    html_file = Path("static/index.html")
    return html_file.read_text(encoding="utf-8")


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    reply = generate_reply(request.message)
    return ChatResponse(reply=reply)
