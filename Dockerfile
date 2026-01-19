FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY server.py .

# Expose default port
EXPOSE 8080

# Set environment variables
ENV PORT=8080
ENV LOG_LEVEL=DEBUG

# Run the server
CMD ["python", "server.py"]
