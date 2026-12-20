"""Shared defaults for GUI, command line and translator."""

DEFAULT_MODEL = "gemini-3.8-flash"
DEFAULT_THINKING_LEVEL = "LOW"

# Upgrade the previous application default when an older GUI settings file is loaded.
LEGACY_DEFAULT_MODELS = {"gemini-3.1-flash-lite"}

RECOMMENDED_GEMINI_MODELS = (
    "gemini-3.8-flash",
    "gemini-3.7-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-pro-preview",
)

RECOMMENDED_OPENAI_MODELS = (
    "gpt-4o-mini",
    "gpt-4o",
    "deepseek-chat",
    "qwen-plus",
)

OPENAI_API_PRESETS = {
    "custom": {
        "label": "自定义 OpenAI 兼容服务",
        "base_url": "",
        "model": "",
        "models": RECOMMENDED_OPENAI_MODELS,
        "key_env": "AUTOSUB_API_KEY",
    },
    "openai": {
        "label": "OpenAI",
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-4o-mini",
        "models": ("gpt-4o-mini", "gpt-4o", "gpt-4.1-mini", "gpt-4.1"),
        "key_env": "OPENAI_API_KEY",
    },
    "deepseek": {
        "label": "DeepSeek",
        "base_url": "https://api.deepseek.com/v1",
        "model": "deepseek-chat",
        "models": ("deepseek-chat", "deepseek-reasoner"),
        "key_env": "DEEPSEEK_API_KEY",
    },
    "dashscope": {
        "label": "通义千问 (DashScope)",
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "model": "qwen-plus",
        "models": ("qwen-plus", "qwen-turbo", "qwen-max"),
        "key_env": "DASHSCOPE_API_KEY",
    },
    "openrouter": {
        "label": "OpenRouter",
        "base_url": "https://openrouter.ai/api/v1",
        "model": "openai/gpt-4o-mini",
        "models": ("openai/gpt-4o-mini", "google/gemini-2.5-flash", "deepseek/deepseek-chat"),
        "key_env": "OPENROUTER_API_KEY",
    },
    "ollama": {
        "label": "Ollama (本地无认证)",
        "base_url": "http://localhost:11434/v1",
        "model": "qwen2.5:7b",
        "models": ("qwen2.5:7b", "qwen2.5:14b", "llama3.1:8b"),
        "key_env": "AUTOSUB_API_KEY",
    },
}


def detect_openai_preset(base_url: str) -> str:
    """Match a normalized API base URL to a known OpenAI-compatible preset key."""
    candidate = str(base_url or "").strip().rstrip("/").lower()
    if not candidate:
        return "custom"
    for key, preset in OPENAI_API_PRESETS.items():
        if key != "custom" and preset["base_url"].rstrip("/").lower() == candidate:
            return key
    return "custom"

RECOMMENDED_WHISPER_MODELS = (
    "large-v3-turbo",
    "large-v3",
    "medium",
    "small",
    "base",
    "tiny",
)

RECOMMENDED_COMPUTE_TYPES = (
    "default",
    "float16",
    "int8",
    "float32",
)
