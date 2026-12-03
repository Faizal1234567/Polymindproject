# Polymind

Polymind is a Python and Streamlit application for comparing and combining responses from several language models through OpenRouter. Auto mode selects a small group of models using keyword and input-length rules, runs those models concurrently, ranks their responses with a simple heuristic, and asks an LLM to merge the top two.

## Features

- Keyword-based routes for deep research, programming, long inputs, and general questions.
- A keyword-based Bloom's Taxonomy label that influences response scoring; it does **not** select the models.
- A manual single-model streaming mode and an Auto multi-model mode.
- Rate-limit retries and a finite fallback chain for non-streaming model calls. Manual streaming does not use that fallback.
- Streamlit chat, bcrypt password hashing, SQLite conversation history, and PDF/DOCX exports.

## Routing and ranking

Auto selects two models for deep research, three for programming or long inputs, and four for general requests. Models are selected from the five entries in `config.py`; availability may change. Selected responses are scored mainly on length, with a keyword bonus and Bloom multiplier. This is a heuristic, not an accuracy measure or a min-max normalization. The NVIDIA model is asked to merge the top two responses and may itself use the configured fallback chain.

## Local setup

Create an OpenRouter API key, then create a private `.env` file in the project root:

```text
OPENROUTER_API_KEY=your_key_here
```

Run with Python:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Or use Docker Desktop:

```powershell
docker compose up -d --build
```

Open http://localhost:8501. See [DOCKER.md](DOCKER.md) for storage, shutdown, and optional sharing instructions. Never commit `.env`, API keys, user databases, or chat exports.

## Evaluation

On 3 December 2026, a 10-prompt local comparison used the same prompts for Auto and the NVIDIA Nemotron 3.5 Super VL single-model streaming mode, with a 60-second request limit. All 10 single requests returned; Auto returned 6 summaries and timed out on 4. One AI reviewer scored completed answers on correctness, completeness, and clarity; the evaluation was not fully blind. Among the six completed pairs, Auto scored higher once, tied four times, and scored lower once. This small exploratory test does not establish an accuracy improvement. [Results](evaluation/ensemble_eval_2026-12-03.csv).

## Limitations

Free model availability and rate limits vary. The application currently has no explicitly configured overall request deadline, so Auto may wait on a slow provider. Failed responses can still enter heuristic ranking. The 60-second timeout described above was enforced by the evaluation harness, not by the application.

## Demo

[Project demo video](https://lnkd.in/p/gHpRMpEy) (external LinkedIn link).
