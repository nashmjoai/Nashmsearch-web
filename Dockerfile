FROM python:3.11-slim

WORKDIR /app

# Install system build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    build-essential \
    libxml2-dev \
    libxslt1-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Set environment variables
ENV PYTHONPATH=/app
ENV SEARXNG_SETTINGS_PATH=/app/nashmsearch/settings.yml
ENV SEARXNG_BIND_ADDRESS=0.0.0.0

EXPOSE 8080

CMD ["sh", "-c", "export SEARXNG_PORT=${PORT:-8080} && python -m nashmsearch.webapp"]
