import os
import sqlite3
import time
import uuid
from pathlib import Path
from typing import Literal
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field
from .retrieval import load_docs, retrieve, grounded_answer
from .provider import chat
from .agent import run_workflow

app = FastAPI(title="Roadmap Docs Lab")
DOCS = load_docs()
DB = Path(os.getenv("ROADMAP_DB", "/tmp/roadmap-lab.sqlite"))
METHOD = Literal["bm25", "char_proxy", "hybrid", "hybrid_rerank"]


class ChatInput(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)


class ChatOutput(BaseModel):
    answer: str


class AskInput(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    method: METHOD = "bm25"
    k: int = Field(default=3, ge=1, le=10)


class Answer(BaseModel):
    answer: str
    citations: list[str]
    abstained: bool


class AgentInput(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    max_steps: int = Field(default=2, ge=1, le=8)


class AgentAnswer(Answer):
    status: str
    trace: list[str]


def record(path: str, status: int, ms: float, request_id: str, tokens: int | None) -> None:
    # Deliberately exclude request/response bodies, keys and personal data.
    with sqlite3.connect(DB, timeout=5) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS requests (request_id TEXT, route TEXT, status INTEGER, latency_ms REAL, tokens INTEGER, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        conn.execute("INSERT INTO requests (request_id, route, status, latency_ms, tokens) VALUES (?,?,?,?,?)", (request_id, path, status, ms, tokens))


@app.middleware("http")
async def telemetry(request: Request, call_next):
    start, rid = time.perf_counter(), str(uuid.uuid4())
    response = await call_next(request)
    # Use the route template rather than arbitrary URLs that could contain data.
    route = getattr(request.scope.get("route"), "path", "/unknown")
    record(route, response.status_code, (time.perf_counter()-start)*1000, rid, getattr(request.state, "tokens", None))
    response.headers["X-Request-ID"] = rid
    return response


@app.get("/healthz")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatOutput)
async def chat_route(body: ChatInput, request: Request):
    try:
        result, request.state.tokens = await chat(body.prompt, key=os.getenv("MODEL_API_KEY", ""), model=os.getenv("MODEL_NAME", "local-model"))
    except Exception:
        # Teaching scaffold: sanitized errors; learners add typed categories.
        raise HTTPException(502, "Provider failed") from None
    return {"answer": result}


@app.post("/ask", response_model=Answer)
def ask_route(body: AskInput):
    hits = retrieve(body.question, DOCS, body.method, body.k)
    return grounded_answer(body.question, hits)


@app.post("/workflow", response_model=AgentAnswer)
def workflow_route(body: AgentInput):
    return run_workflow(body.question, DOCS, max_steps=body.max_steps)
