# Use an official Python image as the base image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the dependency file into the container
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code into the container
COPY app.py .

# Create the directory for persistent database storage
RUN mkdir -p /app/data

# Document the application port
EXPOSE 5001

# Start the Flask application
CMD ["python", "app.py"]