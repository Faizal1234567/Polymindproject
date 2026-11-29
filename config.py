import os
from openai import OpenAI

# ============================================================
# ✅ Base URL (OpenRouter)
# ============================================================
BASE_URL = "https://openrouter.ai/api/v1"

# ============================================================
# ✅ API Key
# ============================================================
OPENROUTER_API_KEY = (
    os.getenv("OPENROUTER_API_KEY")      # Preferred
    or os.getenv("OPENAI_API_KEY")       # Optional fallback
)


# ============================================================
# ✅ Model Map
# ============================================================
MODELS = {
    "nvidia":  "nvidia/nemotron-nano-12b-v2-vl:free",
    "qwen":    "qwen/qwen3-coder:free",
    "deepseek":"deepseek/deepseek-r1-distill-llama-70b:free",
    "tongyi":  "alibaba/tongyi-deepresearch-30b-a3b:free",
    "minimax": "minimax/minimax-m2:free",
    "gemma":   "google/gemma-3-27b-it:free",
}

# ============================================================
# ✅ Fallback mapping
# ============================================================
FALLBACK = {
    "qwen":     MODELS["deepseek"],
    "tongyi":   MODELS["minimax"],
    "deepseek": MODELS["minimax"],
    "nvidia":   MODELS["minimax"],
    "minimax":  MODELS["deepseek"],
    "gemma":    MODELS["minimax"],
}


# ============================================================
# ✅ Return client
# ============================================================
def get_client():
    """
    Creates OpenAI client preconfigured for OpenRouter.
    """
    if not OPENROUTER_API_KEY:
        raise ValueError(
            "❌ Missing OPENROUTER_API_KEY. "
            "Provide via env or Streamlit text field."
        )

    return OpenAI(
        api_key=OPENROUTER_API_KEY,
        base_url=BASE_URL
    )
