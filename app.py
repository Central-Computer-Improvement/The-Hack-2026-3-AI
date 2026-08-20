from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uvicorn
import uuid
from gizibot_engine import GiziBotEngine

app = FastAPI(
    title="GiziBot AI API",
    description="REST API Asisten Pintar Gizi Balita & Posyandu berbasis Gemini AI",
    version="1.0.0"
)

# Inisialisasi Engine GiziBot
bot_engine = GiziBotEngine()

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    status: str
    session_id: str
    response: str
    source: str

@app.get("/")
def read_root():
    return {
        "status": "online",
        "service": "GiziBot AI Engine API",
        "version": "1.0.0",
        "gemini_connected": bot_engine.is_connected
    }

@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "gemini_connected": bot_engine.is_connected,
        "knowledge_base_loaded": bool(bot_engine.knowledge_base)
    }

@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Pesan (message) tidak boleh kosong.")
        
    session_id = request.session_id or str(uuid.uuid4())
    
    result = bot_engine.generate_response(
        user_query=request.message,
        session_id=session_id
    )
    
    return ChatResponse(
        status="success",
        session_id=session_id,
        response=result["response"],
        source=result["source"]
    )

if __name__ == "__main__":
    print("Menjalankan GiziBot API Server di http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
