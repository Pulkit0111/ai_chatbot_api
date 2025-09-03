"""
Simple AI Chatbot API - Perfect for 1.5 hour beginner workshop
Built with FastAPI and LangGraph + OpenAI
"""
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

# LangGraph and OpenAI imports
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.sqlite import SqliteSaver
from typing import Annotated, TypedDict

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="Simple AI Chatbot API",
    description="A beginner-friendly AI chatbot API using FastAPI and LangGraph",
    version="1.0.0"
)

# Pydantic models for request/response
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

class HealthResponse(BaseModel):
    status: str

class ErrorResponse(BaseModel):
    error: str

# Global variables for memory and chatbot
memory_saver = None
chatbot = None

# Initialize OpenAI and LangGraph with Memory
def initialize_chatbot():
    """Initialize the LangGraph chatbot with SQLite memory"""
    global memory_saver, chatbot
    try:
        # Get API key
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        # Initialize OpenAI LLM
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0,
            api_key=openai_api_key
        )
        
        # Define state for LangGraph
        class ChatBotState(TypedDict):
            messages: Annotated[list, add_messages]
        
        # Define chat function
        def chat(state: ChatBotState) -> ChatBotState:
            messages = state["messages"]
            response = llm.invoke(messages)
            return {"messages": [response]}
        
        # Create the graph
        graph = StateGraph(ChatBotState)
        graph.add_node("Chat", chat)
        graph.add_edge(START, "Chat")
        graph.add_edge("Chat", END)
        
        # Initialize SQLite memory (simplified approach)
        import sqlite3
        conn = sqlite3.connect("conversation.db", check_same_thread=False)
        memory_saver = SqliteSaver(conn)
        
        # Compile graph with memory
        chatbot = graph.compile(checkpointer=memory_saver)
        
        return True
        
    except Exception as e:
        print(f"Error initializing chatbot: {e}")
        return False

# Initialize the chatbot
initialize_chatbot()

# Static configuration for memory (single thread for all conversations)
config = {
    "configurable": {
        "thread_id": "1"
    }
}

# API Endpoints

@app.get("/")
async def root():
    """Root endpoint - Welcome message"""
    return {"message": "AI Chatbot API is running!"}

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """Chat with the AI"""
    try:
        # Validate input
        if not request.message or not request.message.strip():
            raise HTTPException(status_code=400, detail="Message is required")
        
        # Check if chatbot is initialized
        if chatbot is None:
            return {"error": "AI service unavailable"}
        
        # Get AI response with memory configuration
        result = chatbot.invoke(
            {"messages": [{"role": "human", "content": request.message}]}, 
            config=config
        )
        
        # Extract response
        if result and "messages" in result and result["messages"]:
            ai_message = result["messages"][-1]
            if hasattr(ai_message, 'content'):
                response_text = ai_message.content
            else:
                response_text = str(ai_message)
        else:
            response_text = "I'm sorry, I couldn't generate a response."
        
        return {"response": response_text}
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Handle any other errors
        print(f"Error in chat endpoint: {e}")
        return {"error": "Something went wrong"}

# Error handler for validation errors
@app.exception_handler(422)
async def validation_exception_handler(request, exc):
    """Handle validation errors"""
    return {"error": "Invalid request format"}

if __name__ == "__main__":
    import uvicorn
    
    print("🚀 Starting Simple AI Chatbot API...")
    print("📚 Visit http://localhost:8000/docs for interactive documentation")
    print("🏥 Health check: http://localhost:8000/health")
    print("💬 Chat endpoint: POST http://localhost:8000/chat")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )