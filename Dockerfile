# Use official lightweight Python 3.11 image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies for MySQL, etc.
RUN apt-get update && apt-get install -y \
    build-essential \
    default-libmysqlclient-dev \
    gcc \
    g++ \
    make \
    wget \
    pkg-config \
    tzdata \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for better caching)
COPY requirements.txt .

# Upgrade pip and install dependencies
RUN pip install --upgrade pip setuptools wheel

# Install Python dependencies
# Using Ta-Lib-Modern instead of building TA-Lib from source
RUN pip install -r requirements.txt

# Copy the rest of the app
COPY . .

# Set timezone
ENV TZ=Asia/Kolkata
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo $TZ > /etc/timezone

# Expose the app port
EXPOSE 9988

# Default command
CMD ["python", "web_server.py"]
