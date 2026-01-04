FROM python:3.9-slim-buster
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8002
# Start both the FastAPI app and a background Kafka consumer
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port 8002 & python consumer.py"]
