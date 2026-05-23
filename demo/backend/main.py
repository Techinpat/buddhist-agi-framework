"""FastAPI backend for the Buddhist Agent web demo."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.agent import BuddhistAgent

app = FastAPI(title="Buddhist AGI Demo API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tighten in production
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = BuddhistAgent()


class ChatRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    action: str
    contact: str
    valence: dict
    perception: list[str]
    intent: str
    mindful_pass: bool
    mindful_reason: str
    trace_id: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "version": "0.1.0"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> ChatResponse:
    try:
        result = agent.invoke({"text": req.text})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return ChatResponse(
        action=result.get("action", ""),
        contact=result.get("contact", ""),
        valence=result.get("valence", {}),
        perception=result.get("perception", []),
        intent=result.get("intent", ""),
        mindful_pass=result.get("mindful_pass", True),
        mindful_reason=result.get("mindful_reason", ""),
        trace_id=result.get("trace_id", ""),
    )
