# Simple AI Chatbot API

A beginner-friendly AI chatbot API built with FastAPI and LangGraph for educational purposes.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Environment Variable
Make sure your `.env` file has:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the API
```bash
python main.py
```

### 4. Test the API
- **Root**: http://localhost:8000/
- **Health**: http://localhost:8000/health
- **Docs**: http://localhost:8000/docs

## 📖 API Endpoints

### GET `/`
Welcome message
```json
{"message": "AI Chatbot API is running!"}
```

### GET `/health`
Health check
```json
{"status": "healthy"}
```

### POST `/chat`
Chat with AI
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'
```

Response:
```json
{"response": "Hello! How can I help you today?"}
```

## 🎯 Perfect for Learning

- Single file (`main.py`) - easy to understand
- Simple error handling with try/except
- No complex sessions or authentication
- Built-in FastAPI documentation at `/docs`

## 🛠️ Workshop Ready

This implementation is designed for a 1.5-hour beginner workshop covering:
- FastAPI basics
- AI integration
- Error handling
- API testing
