"""
路由 - /api/chat  流式对话
"""
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
import json

from core.chat_engine import chat_stream

router = APIRouter()


@router.post("/api/chat")
async def chat(request: Request):
    body = await request.json()
    messages = body.get("messages", [])

    async def generate():
        async for chunk in chat_stream(messages):
            yield f"data: {json.dumps(chunk, ensure_ascii=False)}\n\n"

    return StreamingResponse(generate(), media_type="text/event-stream")
