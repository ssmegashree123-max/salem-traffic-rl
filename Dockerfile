# Use the official lightweight Python image
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Copy all project files into the container
COPY . /app

# Install required libraries
# We include 'openai' for the agent and 'fastapi/uvicorn' for the server
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    pydantic \
    requests \
    openai \
    python-multipart \
    pyyaml

# Hugging Face Spaces specifically look for Port 7860
EXPOSE 7860

# Command to run the FastAPI server
# We point to server/app.py and use port 7860
CMD ["uvicorn", "server.app:app", "--host", "0.0.0.0", "--port", "7860"]
