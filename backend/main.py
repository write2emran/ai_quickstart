import os
from pathlib import Path
from typing import Literal

import anthropic
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

load_dotenv()

MODEL = os.getenv("MODEL", "claude-sonnet-5-5")
DOCS_DIR = Path(__file__).parent / "docs"

client = anthropic.AsyncAnthropic()  # reads ANTHROPIC_API_KEY from the environment

app = FastAPI(title="AI Quickstart")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


class AskRequest(BaseModel):
    question: str


def load_docs() -> str:
    parts = [
        f"## Document: {path.name}\n{path.read_text(encoding='utf-8')}"
        for path in sorted(DOCS_DIR.glob("*.md"))
    ]
    return "\n\n".join(parts) or "(no documents found)"


async def stream_text(system: str, messages: list[dict]):
    async with client.messages.stream(
        model=MODEL,
        max_tokens=1024,
        system=system,
        messages=messages,
    ) as stream:
        async for text in stream.text_stream:
            yield text


@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL}


@app.post("/chat")
async def chat(req: ChatRequest):
    system = "You are a helpful assistant. Keep answers clear and concise."
    messages = [m.model_dump() for m in req.messages]
    return StreamingResponse(stream_text(system, messages), media_type="text/plain")


@app.post("/ask")
async def ask(req: AskRequest):
    system = (
        "Answer the user's question using only the documents below. "
        "If the answer is not in the documents, say so plainly. "
        "Name the document you used.\n\n" + load_docs()
    )
    messages = [{"role": "user", "content": req.question}]
    return StreamingResponse(stream_text(system, messages), media_type="text/plain")
