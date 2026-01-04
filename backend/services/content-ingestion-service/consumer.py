import os
from kafka import KafkaConsumer
import json
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
import time

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
CONTENT_TOPIC = "raw_content_feed"
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "synthetica_content")

def get_mongo_collection():
    retries = 5
    while retries > 0:
        try:
            client = MongoClient(MONGO_URI)
            db = client[MONGO_DB_NAME]
            # The ping command is cheap and does not require auth.
            client.admin.command('ping')
            print("MongoDB connection successful!")
            return db.raw_content
        except ConnectionFailure as e:
            print(f"MongoDB connection failed: {e}. Retrying in 5 seconds...")
            retries -= 1
            time.sleep(5)
    raise Exception("Could not connect to MongoDB after multiple retries.")


def consume_content():
    # Ensure Kafka is available
    consumer_ready = False
    while not consumer_ready:
        try:
            consumer = KafkaConsumer(
                CONTENT_TOPIC,
                bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
                auto_offset_reset='earliest',
                enable_auto_commit=True,
                group_id='content-storage-group',
                value_deserializer=lambda x: json.loads(x.decode('utf-8'))
            )
            consumer_ready = True
            print("Kafka consumer connected.")
        except Exception as e:
            print(f"Could not connect to Kafka: {e}. Retrying in 5 seconds...")
            time.sleep(5)

    content_collection = get_mongo_collection()

    print(f"Starting Kafka consumer for topic: {CONTENT_TOPIC}")
    for message in consumer:
        content_data = message.value
        try:
            # Add a timestamp for when it was processed/stored
            content_data["processed_at"] = datetime.utcnow().isoformat()
            content_collection.insert_one(content_data)
            print(f"Stored content ID {content_data['id']} from Kafka to MongoDB.")
        except Exception as e:
            print(f"Error storing content {content_data.get('id', 'N/A')}: {e}")

if __name__ == "__main__":
    from datetime import datetime
    consume_content()
