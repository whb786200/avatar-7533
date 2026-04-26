"""
7533竹子股票助手 - 主服务
端口: 8005
"""
import sys
if sys.platform == "win32":
    import io, codecs
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", line_buffering=True)
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", line_buffering=True)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

import routers.chat   as chat_router
import routers.config as config_router
import routers.bamboo as bamboo_router

app = FastAPI(
    title="7533竹子股票助手",
    description="基于竹子模板理论的股票分析系统 - 融合时空、地缘政治与岱岱思想",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Routers ──────────────────────────────────────────────────────
app.include_router(chat_router.router)
app.include_router(config_router.router)
app.include_router(bamboo_router.router)

# ─── Static files ─────────────────────────────────────────────────
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return FileResponse("static/index.html")


@app.get("/health")
async def health():
    return {"status": "healthy", "service": "7533竹子股票助手"}


@app.get("/status")
async def status():
    from core.config import load_config
    cfg = load_config()
    return {
        "name": "7533竹子股票助手",
        "version": "1.0.0",
        "port": 8006,
        "model": cfg.get("model", "deepseek-chat"),
        "api_ready": bool(cfg.get("api_key")),
    }


# ─── Entry point ──────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8006)
    args = parser.parse_args()
    print("=" * 50)
    print("  🎋 7533竹子股票助手 启动中...")
    print(f"  访问: http://localhost:{args.port}")
    print(f"  接口文档: http://localhost:{args.port}/docs")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=args.port)
