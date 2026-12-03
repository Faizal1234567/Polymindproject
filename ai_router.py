import time
from openai import RateLimitError
from config import MODELS, FALLBACK, get_client

# ============================================================
# ✅ Bloom level classifier
# ============================================================
def bloom_level(text: str):
    levels = {
        "remember": ["what is", "define", "list", "name"],
        "understand": ["explain", "summarize", "describe"],
        "apply": ["how to", "use", "apply", "example"],
        "analyze": ["analyze", "impact", "compare"],
        "evaluate": ["evaluate", "assess", "should", "recommend"],
        "create": ["design", "build", "write", "compose"],
    }
    t = text.lower()
    for lvl, keys in reversed(list(levels.items())):
        if any(k in t for k in keys):
            return lvl
    return "understand"


# ============================================================
# ✅ Backoff Retry
# ============================================================
def backoff(fn, retries=4):
    last_error = None
    for i in range(retries):
        try:
            return fn()
        except RateLimitError as exc:
            last_error = exc
            time.sleep(2 ** i)
    raise last_error


# ============================================================
# ✅ Non-stream call
# ============================================================
def call_model(model: str, messages: list, attempted=None):
    attempted = set() if attempted is None else attempted
    if model in attempted:
        return {"model": model, "ok": False, "text": "All configured fallback models failed."}
    attempted.add(model)

    def do_call():
        return get_client().chat.completions.create(
            model=model,
            messages=messages
        )
    try:
        resp = backoff(do_call)
        txt = resp.choices[0].message.content
        return {"model": model, "ok": True, "text": str(txt)}
    except Exception:
        # fallback
        for k, v in MODELS.items():
            if v == model:
                fb = FALLBACK.get(k)
                if fb:
                    return call_model(fb, messages, attempted)
        return {"model": model, "ok": False, "text": "Error"}


# ============================================================
# ✅ Stream call
# ============================================================
def stream_model(model: str, messages: list):
    try:
        stream = get_client().chat.completions.create(
            model=model,
            messages=messages,
            stream=True
        )
        for chunk in stream:
            yield chunk.choices[0].delta.content or ""
        yield None
    except Exception as e:
        yield f"\n\n[Stream error: {e}]"
        yield None


# ============================================================
# ✅ Routing logic
# ============================================================
def route_models(text: str):
    t = text.lower()

    # Deep research override
    if "deep research" in t:
        return [MODELS["perplexity"], MODELS["nemotron"]], "Deep Research → Perplexity + Nemotron"

    # Programming
    if any(k in t for k in ["python", "code", "script", "function", "program"]):
        return [
            MODELS["nemotron"],
            MODELS["baidu"],
            MODELS["nvidia"],
        ], "Programming → Nemotron + Baidu + NVIDIA"

    # Long inputs
    if len(t) > 300:
        return [
            MODELS["particle-ai"],
            MODELS["nemotron"],
            MODELS["nvidia"],
        ], "Long → Particle AI + Nemotron + NVIDIA"

    # default
    return [
        MODELS["nvidia"],
        MODELS["perplexity"],
        MODELS["nemotron"],
        MODELS["baidu"],
    ], "General → Multi-model"


# ============================================================
# ✅ Score for ensemble
# ============================================================
def score(txt: str, lvl: str):
    s = len(txt) / 400
    if "reference" in txt.lower():
        s += 0.5
    if lvl in ("analyze", "evaluate", "create"):
        s *= 1.2
    return round(min(s, 10), 2)


# ============================================================
# ✅ Ensemble merge
# ============================================================
def ensemble(responses, lvl: str):
    # Score
    for r in responses:
        r["score"] = score(r["text"], lvl)

    # Keep top-2
    best = sorted(responses, key=lambda x: x["score"], reverse=True)[:2]

    # Create prompt
    body = (
        "You are an expert AI summarizer.\n"
        "Combine these model responses into ONE better answer.\n"
        f"Bloom level: {lvl}\n\n"
    )

    for r in best:
        body += f"### Model: {r['model']}\n{r['text']}\n\n"

    message = [
        {"role": "system", "content": body},
        {"role": "user", "content": "Provide merged final answer now."},
    ]

    out = call_model(MODELS["nvidia"], message)
    return out["text"]


# ============================================================
# ✅ Conversation → messages
# ============================================================
def build_context(system_prompt, conv_messages, latest_user_msg):
    L = len(latest_user_msg)

    if L < 120:
        hist = conv_messages[-6:]
    elif L < 500:
        hist = conv_messages[-18:]
    else:
        hist = conv_messages[-60:]

    messages = [{"role": "system", "content": system_prompt}]
    for r, text, _ in hist:
        messages.append({"role": r, "content": text})

    messages.append({"role": "user", "content": latest_user_msg})
    return messages
