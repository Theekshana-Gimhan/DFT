# DTF Background Removal Tool - Docker Image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies for image processing
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt requirements_gemini.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir -r requirements_gemini.txt

# Copy application code
COPY bg_remover_gemini_pro.py .
COPY setup_*.py ./
COPY configure_gemini_auth.py ./

# Create directories for images
RUN mkdir -p /app/input_images /app/output_images

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:0

# Expose volume for input/output
VOLUME ["/app/input_images", "/app/output_images", "/app/config"]

# Default command (can be overridden)
CMD ["python", "bg_remover_gemini_pro.py"]