# ---------- Base image ----------
FROM python:3.10-slim

# ---------- Set work directory ----------
WORKDIR /app

# ---------- Install system dependencies ----------
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libfreetype6-dev \
    libjpeg62-turbo-dev \
    libpng-dev \
    wget \
    openssl \
    curl \
    && rm -rf /var/lib/apt/lists/*

# ---------- Copy project ----------
COPY . .

# ---------- Install Python dependencies ----------
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# ---------- Prepare persistent DB directory ----------
RUN mkdir -p /app/data \
    && chmod -R 775 /app/data

# ---------- Environment variables ----------
ENV STREAMLIT_SERVER_HEADLESS=true
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ENABLECORS=false
ENV STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=false

# SQLite DB file path
ENV CHAT_DB_PATH=/app/data/chat.db

# ---------- Expose Streamlit port ----------
EXPOSE 8501

# ---------- Start command ----------
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0", "--server.headless=true"]
