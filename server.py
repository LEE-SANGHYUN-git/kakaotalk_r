"""
카카오톡 메신저봇 R 연동 서버 (FastAPI 예시)
────────────────────────────────────────────
실행: uvicorn server:app --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="KakaoBot Bridge Server")


class ChatMessage(BaseModel):
    room: str
    sender: str
    message: str
    isGroup: bool


@app.post("/chat")
async def chat(msg: ChatMessage):
    """
    메신저봇 R에서 POST로 보낸 메시지를 수신하고 응답을 반환합니다.
    'reply' 키를 가진 JSON 객체를 반환하면 봇이 카카오톡에 그 내용을 전송합니다.
    """
    print(f"[{msg.room}] {msg.sender}: {msg.message}")

    # ── 핑 확인 요청 ─────────────────────────────
    if msg.message == "__ping__":
        return JSONResponse({"reply": "pong"})

    # ── 여기에 실제 로직 구현 ─────────────────────
    # 예: Gemini / GPT 호출, DB 조회 등
    reply_text = f"✅ '{msg.message}' 메시지를 받았습니다! (서버 응답)"

    return JSONResponse({"reply": reply_text})


@app.get("/health")
async def health():
    return {"status": "ok"}
