import json
from pathlib import Path

# ─── Paths ────────────────────────────────────────────────────────
_ROOT = Path(__file__).parent.parent
DATA_DIR = _ROOT / "data"

SYSTEM_PROMPT_FILE  = DATA_DIR / "system_prompt.md"
CONFIG_FILE         = DATA_DIR / "config.json"
CONVERSATION_FILE   = DATA_DIR / "conversation.json"


# ─── Helpers ──────────────────────────────────────────────────────
def read_system_prompt() -> str:
    if SYSTEM_PROMPT_FILE.exists():
        return SYSTEM_PROMPT_FILE.read_text(encoding="utf-8")
    return "你是7533竹子股票助手，运用竹子模板理论进行股票分析。"


def load_config() -> dict:
    if CONFIG_FILE.exists():
        try:
            return json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_config(data: dict):
    DATA_DIR.mkdir(exist_ok=True)
    CONFIG_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_conversation() -> list:
    if CONVERSATION_FILE.exists():
        try:
            return json.loads(CONVERSATION_FILE.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []


def save_conversation(messages: list):
    DATA_DIR.mkdir(exist_ok=True)
    # 只保留最近200条
    messages = messages[-200:]
    CONVERSATION_FILE.write_text(
        json.dumps(messages, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
