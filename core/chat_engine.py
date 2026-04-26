"""
聊天引擎 - 7533竹子股票助手
"""
import json
import platform as platform_module
from datetime import datetime
from typing import AsyncIterable, Optional

from openai import AsyncOpenAI

from core.config import load_config, read_system_prompt, load_conversation, save_conversation


def _get_sys_info() -> str:
    s = platform_module.system()
    if s == "Windows":
        return "Windows / PowerShell"
    elif s == "Darwin":
        return "macOS / zsh"
    return "Linux / bash"


def _build_system_prompt() -> str:
    base = read_system_prompt()
    now  = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        base
        + f"\n\n---\n\n## 当前时间\n**{now}**\n\n"
        + "请基于当前时间进行分析，不要假设数据截止日期。\n"
        + f"\n## 运行环境\n{_get_sys_info()}\n"
    )


async def chat_stream(messages: list, app_state=None,
                      temperature: Optional[float] = None) -> AsyncIterable[dict]:
    """
    流式聊天处理器，兼容7528接口规范

    Yields:
        {"type": "delta"|"done"|"error"|"tool_call"|"tool_result", ...}
    """
    cfg = load_config()
    api_key = cfg.get("api_key", "")
    if not api_key:
        yield {"type": "error", "content": "未配置 API Key，请在 data/config.json 中设置 api_key"}
        return

    client = AsyncOpenAI(
        api_key=api_key,
        base_url=cfg.get("base_url", "https://api.deepseek.com/v1"),
    )

    system_content = _build_system_prompt()
    full_messages  = [{"role": "system", "content": system_content}] + messages

    if temperature is None:
        temperature = max(cfg.get("temperature", 0.6), 0.3)

    try:
        stream = await client.chat.completions.create(
            model=cfg.get("model", "deepseek-chat"),
            messages=full_messages,
            stream=True,
            temperature=temperature,
            max_tokens=cfg.get("max_tokens", 8192),
        )

        full_content = ""
        async for chunk in stream:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta
            if delta.content:
                full_content += delta.content
                yield {"type": "delta", "content": delta.content}

        yield {"type": "done"}

        # 持久化对话
        history = load_conversation()
        history += messages
        history.append({"role": "assistant", "content": full_content})
        save_conversation(history)

    except Exception as e:
        yield {"type": "error", "content": str(e)}
