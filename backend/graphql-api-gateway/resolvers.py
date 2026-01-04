import os
import httpx
from ariadne import QueryType, MutationType

query = QueryType()
mutation = MutationType()

# Microservice URLs from environment variables
USER_PROFILE_SERVICE_URL = os.getenv("USER_PROFILE_SERVICE_URL", "http://localhost:8001")
PERSONALIZATION_SERVICE_URL = os.getenv("PERSONALIZATION_SERVICE_URL", "http://localhost:8003")
SUMMARIZATION_SERVICE_URL = os.getenv("SUMMARIZATION_SERVICE_URL", "http://localhost:8004")
KNOWLEDGE_GRAPH_SERVICE_URL = os.getenv("KNOWLEDGE_GRAPH_SERVICE_URL", "http://localhost:8005")

@query.field("hello")
def resolve_hello(*_):
    return "Hello from Synthetica Insight GraphQL API Gateway!"

@query.field("personalizedFeed")
async def resolve_personalized_feed(*_, userId: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{PERSONALIZATION_SERVICE_URL}/feed/{userId}")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        print(f"Error fetching personalized feed: {e}")
        return []

@query.field("articleSummary")
async def resolve_article_summary(*_, articleId: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{SUMMARIZATION_SERVICE_URL}/summarize/{articleId}")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        print(f"Error fetching article summary: {e}")
        return None

@query.field("knowledgeGraph")
async def resolve_knowledge_graph(*_, userId: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{KNOWLEDGE_GRAPH_SERVICE_URL}/graph/{userId}")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as e:
        print(f"Error fetching knowledge graph: {e}")
        return {"nodes": [], "edges": []}

@query.field("knowledgeGraphAnswer")
async def resolve_knowledge_graph_answer(*_, userId: str, question: str):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{KNOWLEDGE_GRAPH_SERVICE_URL}/qna", json={
                "userId": userId,
                "question": question
            })
            response.raise_for_status()
            return response.json().get("answer", "Sorry, I couldn't find an answer.")
    except httpx.HTTPStatusError as e:
        print(f"Error asking knowledge graph: {e}")
        return "Error: Could not process your question."

@mutation.field("updateUserPreferences")
async def resolve_update_user_preferences(*_, userId: str, preferences: list[str]):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{USER_PROFILE_SERVICE_URL}/users/{userId}/preferences", json={
                "preferences": preferences
            })
            response.raise_for_status()
            return response.status_code == 200
    except httpx.HTTPStatusError as e:
        print(f"Error updating user preferences: {e}")
        return False
