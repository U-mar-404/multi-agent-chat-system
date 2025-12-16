# Multi-Agent Chat System Dockerfile
# Base image with Python 3.11
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    STREAMLIT_SERVER_PORT=8501 \
    STREAMLIT_SERVER_ADDRESS=0.0.0.0

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY streamlit_app.py .
COPY main.py .
COPY agents.py .
COPY agents_ui.py .
COPY planner.py .
COPY memory.py .
COPY logger.py .
COPY knowledge_base.json .

# Create directory for memory storage
RUN mkdir -p /app/data

# Set environment variable for memory storage location
ENV MEMORY_STORAGE=/app/data/memory_storage.json

# Create a non-root user for security
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8501/_stcore/health || exit 1

# Default command - Run Streamlit UI
CMD ["streamlit", "run", "streamlit_app.py", "--server.address", "0.0.0.0"]

# Alternative: Run terminal version
# CMD ["python", "-u", "main.py"]

# Labels for metadata
LABEL maintainer="Multi-Agent System Team" \
    description="Multi-agent chat system with Streamlit UI" \
    version="2.0"