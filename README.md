# Polymind

Polymind is a Streamlit application that routes a question to one or more large language models (LLMs) based on its domain and Bloom's Taxonomy cognitive-complexity level. It uses OpenRouter for model access and combines multi-model results into a final response.

## Features

- Bloom's Taxonomy-guided query complexity assessment
- Domain-aware routing for coding, mathematics, research, and general questions
- Single-model and multi-model ensemble workflows
- Response ranking and summarisation
- Streamlit interface with authentication and chat history
- Docker support for consistent deployment

## How it works

1. The user submits a question through the Streamlit interface.
2. Polymind analyses the query's domain and cognitive complexity.
3. The router selects one or more suitable OpenRouter models.
4. Selected models generate responses in parallel when needed.
5. An ensemble stage ranks and consolidates the responses into a final answer.

## Requirements

- Python 3.10+
- An OpenRouter API key

## Setup

~~~bash
git clone https://github.com/Faizal1234567/Polymindproject.git
cd Polymindproject
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
~~~

Create a `.env` file in the project root:

~~~env
OPENROUTER_API_KEY=your_api_key_here
~~~

Then start the application:

~~~bash
streamlit run app.py
~~~

## Docker

~~~bash
docker build -t polymind .
docker run --env-file .env -p 8501:8501 polymind
~~~

## Technology stack

- Python and Streamlit
- OpenRouter and OpenAI-compatible APIs
- SQLAlchemy and bcrypt
- Pandas and NumPy
- ReportLab and python-docx

## Security

Keep API keys in `.env`; this file is excluded from version control.
