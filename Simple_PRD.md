# Simple AI Chatbot API - Product Requirements Document

## Overview
Create a minimal FastAPI application that exposes an AI chatbot using LangGraph and OpenAI. This is designed for a 1.5-hour beginner workshop to teach API development for AI applications.

## Learning Objectives
- Understand how to create APIs with FastAPI
- Learn to integrate AI models into web applications
- Practice basic error handling in API development
- Experience building a complete AI application from scratch

## Target Audience
- Beginners with basic Python knowledge
- Developers new to API development
- Anyone interested in AI application development

## Scope - What We'll Build

### Core Features (Must Have)
1. **Single Chat Endpoint** - Send message, get AI response
2. **Health Check Endpoint** - Verify API is working
3. **Basic Error Handling** - Simple try/catch for common errors
4. **Environment Configuration** - API key management

### Out of Scope (Too Complex for Beginners)
- Session management and conversation history
- User authentication
- Database integration
- Advanced error handling
- Rate limiting
- Complex validation
- Multiple models support

## API Design

### 1. Chat Endpoint
**POST** `/chat`

**Request:**
```json
{
  "message": "Hello, how are you?"
}
```

**Response:**
```json
{
  "response": "I'm doing well, thank you! How can I help you today?"
}
```

### 2. Health Check Endpoint
**GET** `/health`

**Response:**
```json
{
  "status": "healthy"
}
```

### 3. Root Endpoint
**GET** `/`

**Response:**
```json
{
  "message": "AI Chatbot API is running!"
}
```

## Technical Requirements

### Framework & Dependencies
- **FastAPI** - Web framework (simple and fast)
- **Uvicorn** - ASGI server
- **LangChain + OpenAI** - AI functionality (reuse existing code)
- **Python-dotenv** - Environment variables

### File Structure
```
simple_chatbot_api/
├── main.py          # Single file with everything
├── .env            # Environment variables
└── requirements.txt # Dependencies
```

### Environment Variables
```env
OPENAI_API_KEY=your_api_key_here
```

## Implementation Plan (1.5 Hours)

### Phase 1: Setup (15 minutes)
- Install FastAPI and dependencies
- Create basic project structure
- Set up environment variables

### Phase 2: Basic API (30 minutes)
- Create FastAPI app
- Add root endpoint
- Add health check endpoint
- Test with browser/curl

### Phase 3: AI Integration (30 minutes)
- Copy LangGraph chatbot code
- Create chat endpoint
- Test AI functionality

### Phase 4: Error Handling (10 minutes)
- Add try/except blocks
- Handle OpenAI API errors
- Test error scenarios

### Phase 5: Testing & Documentation (5 minutes)
- Test all endpoints
- View automatic documentation at `/docs`

## Success Criteria

### Functional Requirements
✅ API responds to chat messages with AI-generated responses  
✅ Health check endpoint returns status  
✅ Basic error handling prevents crashes  
✅ Environment variables work correctly  

### Learning Outcomes
✅ Students understand FastAPI basics  
✅ Students can integrate AI into web applications  
✅ Students know how to handle errors in APIs  
✅ Students can test APIs using built-in documentation  

## Error Handling Strategy

### Simple Error Categories
1. **OpenAI API Errors** - Return "AI service unavailable"
2. **Missing Message** - Return "Message is required"
3. **General Errors** - Return "Something went wrong"

### Error Response Format
```json
{
  "error": "Error message here"
}
```

## Testing Strategy

### Manual Testing
- Browser for GET endpoints
- FastAPI docs for POST endpoints
- Curl commands for advanced testing

### Test Cases
1. Send normal chat message
2. Send empty message
3. Health check
4. Invalid OpenAI API key
5. API documentation access

## Workshop Flow

### Introduction (10 min)
- What are APIs?
- Why FastAPI?
- What we're building today

### Hands-on Coding (70 min)
- Follow implementation phases
- Code together, explain each step
- Test frequently

### Wrap-up (10 min)
- Review what we built
- Discuss next steps
- Q&A

## Key Teaching Points

### FastAPI Concepts
- Decorators for endpoints
- Request/response models
- Automatic documentation
- Type hints

### AI Integration
- Using existing AI code in APIs
- Environment variable security
- Error handling for external services

### Best Practices
- Keep it simple for beginners
- Test early and often
- Use meaningful error messages
- Document your API

## Deliverables

### For Students
- Working AI chatbot API
- Understanding of FastAPI basics
- Knowledge of AI integration
- Basic error handling skills

### Code Structure
```python
# main.py - Everything in one file for simplicity
from fastapi import FastAPI
from pydantic import BaseModel
# ... rest of the code
```

## Success Metrics

### Technical
- All endpoints working correctly
- No unhandled exceptions
- Proper error responses

### Educational
- Students can explain what they built
- Students can modify the code
- Students understand next steps for improvement

## Next Steps (Beyond Workshop)

### Immediate Improvements
- Add request validation
- Improve error messages
- Add logging

### Advanced Features
- Session management
- Multiple AI models
- User authentication
- Database storage

## Resources for Students

### Documentation
- FastAPI official docs
- OpenAI API documentation
- LangChain documentation

### Tools
- Postman for API testing
- VS Code for development
- Git for version control

---

**Workshop Goal**: Build a working AI chatbot API in 1.5 hours while learning FastAPI fundamentals and AI integration basics.
