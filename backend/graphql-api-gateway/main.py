from fastapi import FastAPI, Request
from ariadne.asgi import GraphQL
from .schema import schema

app = FastAPI(title="Synthetica Insight GraphQL Gateway")

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "graphql-api-gateway"}

# Mount the GraphQL endpoint
app.mount("/graphql", GraphQL(schema, debug=True))

# In a real application, you might add more global middleware, error handling, etc.
