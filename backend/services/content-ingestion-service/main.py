import os
from fastapi import FastAPI, BackgroundTasks, HTTPException
from kafka import KafkaProducer
import json
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Content Ingestion Service")

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
CONTENT_TOPIC = "raw_content_feed"

producer = KafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
                         value_serializer=lambda v: json.dumps(v).encode('utf-8'))

def fetch_and_publish_content(url: str, source: str):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        # Simple content extraction - would be more sophisticated in reality
        title = soup.find('title').get_text() if soup.find('title') else 'No Title'
        paragraphs = soup.find_all('p')
        text_content = '\n'.join([p.get_text() for p in paragraphs])

        content_data = {
            "id": str(hash(url + str(datetime.now()))), # Simple unique ID
            "url": url,
            "title": title,
            "raw_text": text_content,
            "source": source,
            "timestamp": datetime.utcnow().isoformat()
        }
        producer.send(CONTENT_TOPIC, content_data)
        producer.flush()
        print(f"Published content from {url} to Kafka")
    except Exception as e:
        print(f"Error fetching or publishing content from {url}: {e}")

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "content-ingestion-service"}

@app.post("/ingest")
async def ingest_content(url: str, source: str, background_tasks: BackgroundTasks):
    """Endpoint to trigger content ingestion from a given URL."""
    background_tasks.add_task(fetch_and_publish_content, url, source)
    return {"message": f"Ingestion of {url} triggered. Check logs for status."}
