import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import random
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from dotenv import load_dotenv
import time

from .ml_models import PersonalizationModel

load_dotenv()

app = FastAPI(title="Personalization Service")

USER_PROFILE_SERVICE_URL = os.getenv("USER_PROFILE_SERVICE_URL", "http://localhost:8001")
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "synthetica_content")

# Initialize ML model
personalization_model = PersonalizationModel()

class FeedItem(BaseModel):
    id: str
    title: str
    summary: str
    source: str
    trustScore: float
    url: str

def get_mongo_collection():
    retries = 5
    while retries > 0:
        try:
            client = MongoClient(MONGO_URI)
            db = client[MONGO_DB_NAME]
            client.admin.command('ping') # Check connection
            return db.raw_content # Collection for raw content, ideally would be processed_content
        except ConnectionFailure as e:
            print(f"MongoDB connection failed: {e}. Retrying in 5 seconds...")
            retries -= 1
            time.sleep(5)
    raise Exception("Could not connect to MongoDB after multiple retries.")

content_collection = None

@app.on_event("startup")
async def startup_db_client():
    global content_collection
    content_collection = get_mongo_collection()

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "personalization-service"}

@app.get("/feed/{user_id}", response_model=List[FeedItem])
async def get_personalized_feed(user_id: str):
    try:
        async with httpx.AsyncClient() as client:
            user_profile_response = await client.get(f"{USER_PROFILE_SERVICE_URL}/users/{user_id}/preferences")
            user_profile_response.raise_for_status()
            user_preferences = user_profile_response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=f"Could not fetch user preferences: {e.response.text}")
    except httpx.RequestError as e:
        raise HTTPException(status_code=500, detail=f"Network error fetching user preferences: {e}")

    if not content_collection:
        raise HTTPException(status_code=500, detail="MongoDB not connected.")

    # Simulate fetching candidate content based on preferences or recent data
    query = {}
    if user_preferences:
        # Simple keyword matching for demo
        query = {"$or": [{
            "raw_text": {"$regex": p, "$options": "i"}}
            for p in user_preferences
        ]}
    
    candidate_content_docs = list(content_collection.find(query).limit(50))

    # Convert MongoDB documents to a format suitable for the ML model
    content_data_for_ml = [
        {
            "id": str(doc['_id']),
            "title": doc.get('title', 'No Title'),
            "text": doc.get('raw_text', ''),
            "source": doc.get('source', 'Unknown'),
            "metadata": {"timestamp": doc.get('timestamp', '')}
        }
        for doc in candidate_content_docs
    ]

    if not content_data_for_ml:
        return []

    # Use the personalization model to rank content
    ranked_content = personalization_model.rank_content(user_preferences, content_data_for_ml)

    # Simulate bias detection and summarization integration
    # In a real system, these would be calls to other microservices
    personalized_feed = []
    for item in ranked_content:
        # Placeholder values for summary and trust score
        summary = item['text'][:200] + "... [Intelligent summary placeholder]"
        trust_score = random.uniform(0.3, 0.95) # Simulated score
        
        personalized_feed.append(FeedItem(
            id=item['id'],
            title=item['title'],
            summary=summary,
            source=item['source'],
            trustScore=trust_score,
            url=item['url'] # Assuming original content doc has 'url'
        ))

    return personalized_feed
