# Use a lightweight Python version
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies for building Python packages (gcc, etc.)
# This fixes the "exit code: 1" error during pip install
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# (Command is handled by docker-compose)