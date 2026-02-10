FROM python:3.8

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend code
COPY . .

# Create flags directory
RUN mkdir -p /app/flags

# Make start script executable
RUN chmod +x start.sh

# Expose port
EXPOSE 8000

# Run startup script
CMD ["./start.sh"]
