import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException 
from fastapi.responses import FileResponse
from google import genai
from pydantic import BaseModel

load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None

app = FastAPI()


class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
async def home():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.post("/api/chat")
async def chat(payload: ChatRequest):
    if not payload.prompt.strip():
        raise HTTPException(status_code=400, detail="prompt is required")
    if client is None:
        raise HTTPException(
            status_code=503, detail="LLM_API_KEY is not configured"
        )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=payload.prompt,
        )
        return {"reply": response.text}
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Gemini API error: {str(e)}"
        )