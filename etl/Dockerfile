FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    cron \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create data directory
RUN mkdir -p /data

# Create non-root user
RUN useradd -m -u 1000 etluser && chown -R etluser:etluser /app /data
USER etluser

# Run the ETL pipeline
CMD ["python", "pipeline.py"]
