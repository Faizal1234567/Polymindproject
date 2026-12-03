import os
from openai import OpenAI
from dotenv import load_dotenv

# Make local development use the project's ignored .env file. Deployment
# environments can still supply the same variables directly.
load_dotenv()

# ✅ Base URL (OpenRouter)
BASE_URL = "https://openrouter.ai/api/v1"

# ✅ API Key
OPENROUTER_API_KEY = (
    os.getenv("OPENROUTER_API_KEY")      # Preferred
    or os.getenv("OPENAI_API_KEY")       # Optional fallback
)
# ✅ Model Map
MODELS = {
    "nvidia":  "nvidia/nemotron-3.5-super-vl:free",
    "perplexity" : "perplexity/pplx-decider-v1.3:free",
    "nemotron" : "nvidia/nemotron-3-ultra-550b-a55b:free",
    "baidu" : "baidu/ernie-5.5-flash-preview:free",
    "particle-ai" : "particle-ai/particle-1:free"
}
# ✅ Fallback mapping
FALLBACK = {
    "nvidia":     MODELS["perplexity"],
    "perplexity":   MODELS["nemotron"],
    "nemotron": MODELS["baidu"],
    "baidu": MODELS["particle-ai"],
    # Keep the fallback chain finite.  A missing/failed final provider should
    # return an error instead of recursing back to a previously tried model.
    "particle-ai": None,
}
# ✅ Return client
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
