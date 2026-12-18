# Healthcare Chatbot

A beginner-friendly chatbot web application built with Python and FastAPI.

## Features

- Simple browser-based chat interface
- FastAPI backend with a `POST /chat` endpoint
- Basic demonstration response logic for common general-health topics
- JSON request validation using Pydantic
- Interactive API documentation provided by FastAPI

## Technology stack

- Python
- FastAPI
- Uvicorn
- HTML, CSS and JavaScript

## Project structure

```text
healthcare-chatbot/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── static/
    └── index.html
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/healthcare-chatbot.git
cd healthcare-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS/Linux**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
uvicorn app:app --reload
```

Open http://127.0.0.1:8000 in your browser.

FastAPI API documentation: http://127.0.0.1:8000/docs

## Test the API

Send a POST request to `/chat` with this JSON body:

```json
{
  "message": "What general information can you share about fever?"
}
```

Example response format:

```json
{
  "reply": "Fever can have many causes..."
}
```

## Important project note

The included `generate_reply()` function uses simple rule-based demonstration responses. It is **not** a Generative AI model and does not connect to an external AI provider. If your original project used a specific NLP or Generative AI model, integrate that actual model in `generate_reply()` and update this README to identify it accurately.

## Healthcare safety notice

This is an educational demonstration, not a medical device. It does not diagnose conditions, prescribe medicines, or replace professional medical advice. For emergencies, contact local emergency services.

## Future improvements

- Integrate a verified Generative AI/NLP model
- Add user authentication
- Store chat history securely, with user consent
- Add multilingual support
- Add automated tests and deployment configuration
