# Synthetica Insight

Synthetica Insight is an advanced AI-driven web application designed to combat information overload, echo chambers, and misinformation. It acts as a personalized intelligence platform, offering hyper-personalized content, multi-perspective summarization, algorithmic bias detection, trend spotting, and an interactive knowledge graph.

## Architecture Overview

Synthetica Insight employs a microservices architecture, orchestrated with Docker and `docker-compose` for local development. Key components include:

*   **Frontend (Next.js/React/TypeScript):** User interface for consuming personalized content, summaries, and interacting with the knowledge graph.
*   **GraphQL API Gateway (Python/FastAPI + Ariadne):** Serves as a unified entry point for the frontend, aggregating data from various backend microservices.
*   **User Profile Service (Python/FastAPI):** Manages user authentication, preferences, and historical interactions (PostgreSQL).
*   **Content Ingestion Service (Python/FastAPI):** Ingests raw content from various sources, publishes to Kafka, and stores in MongoDB.
*   **Personalization Service (Python/FastAPI):** Applies ML models to user profiles and content embeddings to curate personalized feeds.
*   **Summarization Service (Go/FastAPI - example in Go):** Generates concise, multi-perspective summaries of articles using advanced NLP models.
*   **Bias Detection Service (Python/FastAPI):** Analyzes content for bias, sensationalism, and cross-references with fact-checking databases to assign a Trust Score.
*   **Knowledge Graph Service (Python/FastAPI):** Manages the personalized knowledge graph (Neo4j) and facilitates natural language Q&A (Vector DB).
*   **Databases:**
    *   **PostgreSQL:** For structured data like user profiles, preferences, and content metadata.
    *   **MongoDB:** For large-scale unstructured content and document storage.
    *   **Neo4j:** For the interactive knowledge graph, mapping entities and relationships.
    *   **Vector Database (e.g., Pinecone/Weaviate - simulated):** For semantic search and storing content/entity embeddings.
*   **Apache Kafka:** For real-time data streaming, facilitating content ingestion and inter-service communication.

## Setup and Local Development

1.  **Prerequisites:** Docker and Docker Compose installed.
2.  **Environment Variables:** Copy `.env.example` to `.env` and fill in any necessary values (e.g., database credentials, API keys).
    bash
    cp .env.example .env
    
3.  **Build and Run:** Use Docker Compose to bring up all services.
    bash
    docker-compose up --build
    
    This command will build the Docker images for all services and start them. It might take a few minutes on the first run.
4.  **Database Initialization:** Once PostgreSQL and Neo4j are running, you might need to initialize their schemas. Refer to `scripts/init_db.sh`.
    bash
    # Example: Run after services are up
    docker-compose exec postgres psql -U user -d synthetica -c "CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, username VARCHAR UNIQUE, email VARCHAR UNIQUE);"
    # For Neo4j, connection typically handled by the service itself.
    

## Accessing Services

*   **Frontend:** `http://localhost:3000`
*   **GraphQL API Gateway:** `http://localhost:8000/graphql`
*   **User Profile Service:** `http://localhost:8001`
*   **Content Ingestion Service:** `http://localhost:8002`
*   **Personalization Service:** `http://localhost:8003`
*   **Summarization Service:** `http://localhost:8004`
*   **Knowledge Graph Service:** `http://localhost:8005`

## Key Functionalities (Code Representation)

*   **Hyper-Personalized Content Curation:** Demonstrated by `personalization-service` interacting with `user-profile-service` and potentially content embeddings from `content-ingestion-service`.
*   **Intelligent Multi-Perspective Summarization:** Handled by `summarization-service`.
*   **Algorithmic Bias Detection & Trust Scoring:** Placeholder for a `bias-detection-service` (not fully implemented in this minimal repo but its place is in `backend/services/`).
*   **Trend Spotting & Predictive Analytics:** Placeholder for a `trend-analysis-service` (not fully implemented in this minimal repo).
*   **Interactive Knowledge Graph & Q&A:** Implemented via `knowledge-graph-service` and Neo4j/Vector DB interaction.
*   **Privacy-First Design:** Implemented at an architectural level by design and secure practices in services (e.g., token-based authentication, data minimization), though not explicitly shown in detail in this initial code.
