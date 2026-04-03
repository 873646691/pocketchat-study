"""
学习用 API：PocketChat
- 快速入门版本：后端使用简单规则引擎，后续可接入 PocketFlow 推理引擎
注释均为中文，便于理解与扩展
"""
from fastapi import FastAPI
from pydantic import BaseModel
from pathlib import Path
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from core.chat_engine import ChatEngine

app = FastAPI(title="PocketChat 学习版")

class ChatRequest(BaseModel):
    message: str

_engine = ChatEngine()


@app.post("/api/chat")
async def chat(req: ChatRequest):
    user_msg = req.message
    reply = _engine.generate_reply(user_msg)
    return {"reply": reply}

# main.py
# ↓
# parents[0] → api
# parents[1] → pocketchat
# parents[2] → project
@app.get("/")
async def index():
    web_index = Path(__file__).resolve().parents[1] / "web" / "index.html"
    return FileResponse(str(web_index))

# 静态资源挂载，方便在本地访问前端
web_static_dir = Path(__file__).resolve().parents[1] / "web"
if web_static_dir.exists():
    app.mount("/web", StaticFiles(directory=str(web_static_dir)), name="web")
