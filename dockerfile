# Use official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy code and requirements
COPY . /app

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose Flask port
EXPOSE 5000

# Set environment variables
ENV FLASK_APP=restinterface.py
ENV FLASK_RUN_HOST=0.0.0.0

# Run Flask
CMD ["flask", "run"]