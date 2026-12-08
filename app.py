import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException 
from fastapi.responses import FileResponse
from google import genai
from pydantic import BaseModel

load_dotenv()

API_KEY = os.getenv("LLM_API_KEY")
if not API_KEY:
    raise RuntimeError("LLM_API_KEY is missing in .env")

client = genai.Client(api_key=API_KEY)

app = FastAPI()


class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
async def home():
    return FileResponse("index.html")
@app.post("/api/chat")
async def chat(payload: ChatRequest):
    if not payload.prompt.strip():
        raise HTTPException(status_code=400, detail="prompt is required")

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
class ChatRequest(BaseModel):
    prompt: str


@app.post("/api/chat")
async def chat(payload: ChatRequest):
    if not payload.prompt.strip():
        raise HTTPException(status_code=400, detail="prompt is required")

    # Call your chosen LLM provider SDK or REST API here using API_KEY
    return {"reply": "Backend received prompt and has API key loaded"}