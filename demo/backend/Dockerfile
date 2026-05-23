FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential git \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml README.md ./
COPY src ./src
COPY demo/backend ./demo/backend

RUN pip install --no-cache-dir -e ".[demo]"

ENV PYTHONUNBUFFERED=1
ENV CHROMA_PATH=/data/memory

EXPOSE 8000

CMD ["uvicorn", "demo.backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
