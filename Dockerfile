# Start from a small Python base image
FROM python:3.11-slim

# Create a working directory inside the container
WORKDIR /app

# Copy dependencies first (for caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your source code
COPY app ./app
COPY .env .

# Expose FastAPI’s port
EXPOSE 8000

# Start the FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
