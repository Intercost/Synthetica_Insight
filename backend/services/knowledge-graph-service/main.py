import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from dotenv import load_dotenv

from .neo4j_client import Neo4jClient
from .vector_db_client import VectorDBClient

load_dotenv()

app = FastAPI(title="Knowledge Graph Service")

neo4j_client: Neo4jClient = None
vector_db_client: VectorDBClient = None

@app.on_event("startup")
async def startup_event():
    global neo4j_client, vector_db_client
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password = os.getenv("NEO4J_PASSWORD", "password")
    neo4j_client = Neo4jClient(neo4j_uri, neo4j_user, neo4j_password)

    vector_db_api_key = os.getenv("VECTOR_DB_API_KEY", "dummy-api-key")
    vector_db_environment = os.getenv("VECTOR_DB_ENVIRONMENT", "dummy-env")
    vector_db_client = VectorDBClient(vector_db_api_key, vector_db_environment, "synthetica-kg")

@app.on_event("shutdown")
async def shutdown_event():
    if neo4j_client:
        neo4j_client.close()

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "knowledge-graph-service"}

class KnowledgeGraphNode(BaseModel):
    id: str
    label: str
    type: str

class KnowledgeGraphEdge(BaseModel):
    source: str
    target: str
    label: str

class KnowledgeGraph(BaseModel):
    nodes: List[KnowledgeGraphNode]
    edges: List[KnowledgeGraphEdge]

class QnARequest(BaseModel):
    userId: str
    question: str

@app.get("/graph/{user_id}", response_model=KnowledgeGraph)
async def get_knowledge_graph(user_id: str):
    # Simulate fetching a personalized knowledge graph
    # In reality, this would query Neo4j based on user_id and linked content
    nodes, edges = neo4j_client.get_user_graph_data(user_id)
    if not nodes and not edges:
        # Populate with dummy data if nothing found
        nodes = [
            {"id": "user123", "label": "User: user123", "type": "User"},
            {"id": "AI", "label": "AI", "type": "Concept"},
            {"id": "Information_Overload", "label": "Information Overload", "type": "Problem"},
            {"id": "Synthetica_Insight", "label": "Synthetica Insight", "type": "Product"},
            {"id": "ML", "label": "Machine Learning", "type": "Concept"},
        ]
        edges = [
            {"source": "user123", "target": "AI", "label": "INTERESTED_IN"},
            {"source": "user123", "target": "Information_Overload", "label": "SUFFERING_FROM"},
            {"source": "Synthetica_Insight", "target": "Information_Overload", "label": "SOLVES"},
            {"source": "Synthetica_Insight", "target": "ML", "label": "USES"},
            {"source": "ML", "target": "AI", "label": "PART_OF"},
        ]

    kg_nodes = [KnowledgeGraphNode(id=n['id'], label=n['label'], type=n['type']) for n in nodes]
    kg_edges = [KnowledgeGraphEdge(source=e['source'], target=e['target'], label=e['label']) for e in edges]
    return KnowledgeGraph(nodes=kg_nodes, edges=kg_edges)

@app.post("/qna")
async def ask_knowledge_graph(request: QnARequest):
    # This is where the core Q&A logic would reside.
    # 1. Embed the question using an NLP model.
    # 2. Perform a semantic search in the vector database to find relevant entities/concepts/documents.
    # 3. Use the relevant results to query Neo4j for relationships.
    # 4. Synthesize an answer, possibly using a RAG (Retrieval Augmented Generation) model.

    # Dummy answer based on keywords
    question_lower = request.question.lower()
    if "synthetica insight" in question_lower or "what is synthetica" in question_lower:
        return {"answer": "Synthetica Insight is an AI-driven personalized intelligence platform that combats information overload, echo chambers, and misinformation.", "sources": []}
    elif "bias" in question_lower or "trust score" in question_lower:
        return {"answer": "Synthetica Insight uses advanced NLP to detect algorithmic bias and provides a 'Trust Score' for content and sources.", "sources": []}
    elif "knowledge graph" in question_lower:
        return {"answer": "The interactive knowledge graph maps entities, concepts, and relationships, allowing users to explore topics and ask natural language questions.", "sources": []}
    
    # Simulate vector DB search for relevant nodes/edges
    # relevant_docs = await vector_db_client.query_by_text(request.question)
    
    # If relevant_docs exist, query Neo4j with their IDs to get context
    # then formulate an answer.

    return {"answer": f"I'm sorry, I couldn't find a direct answer to '{request.question}' in your current knowledge graph. Try asking about core functionalities like 'summarization' or 'bias detection'.", "sources": []}
