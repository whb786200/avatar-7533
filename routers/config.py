"""
路由 - /api/config  配置读写
"""
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

from core.config import load_config, save_config

router = APIRouter()


class ConfigPatch(BaseModel):
    api_key:   Optional[str] = None
    base_url:  Optional[str] = None
    model:     Optional[str] = None
    temperature: Optional[float] = None
    max_tokens:  Optional[int] = None


@router.get("/api/config")
async def get_config():
    cfg = load_config()
    # 脱敏：不返回完整 key
    safe = {k: v for k, v in cfg.items() if k not in ("api_key",)}
    if cfg.get("api_key"):
        safe["api_key"] = cfg["api_key"][:8] + "****"
    return safe


@router.post("/api/config")
async def update_config(patch: ConfigPatch):
    cfg = load_config()
    if patch.api_key    is not None: cfg["api_key"]    = patch.api_key
    if patch.base_url   is not None: cfg["base_url"]   = patch.base_url
    if patch.model      is not None: cfg["model"]      = patch.model
    if patch.temperature is not None: cfg["temperature"] = patch.temperature
    if patch.max_tokens  is not None: cfg["max_tokens"]  = patch.max_tokens
    save_config(cfg)
    return {"status": "ok"}
