from neo4j import GraphDatabase, basic_auth
import logging

log = logging.getLogger(__name__)

class Neo4jClient:
    def __init__(self, uri, user, password):
        self.driver = None
        try:
            self.driver = GraphDatabase.driver(uri, auth=basic_auth(user, password))
            self.driver.verify_connectivity()
            log.info("Neo4j driver initialized and connected.")
        except Exception as e:
            log.error(f"Failed to connect to Neo4j at {uri}: {e}")

    def close(self):
        if self.driver:
            self.driver.close()
            log.info("Neo4j driver closed.")

    def _execute_query(self, query, parameters=None):
        if not self.driver:
            log.error("Neo4j driver is not initialized.")
            return []
        with self.driver.session() as session:
            result = session.run(query, parameters)
            return [record for record in result]

    def get_user_graph_data(self, user_id: str):
        """
        Retrieves a subgraph relevant to the user.
        This is a simplified example. In reality, this would be a more complex query
        involving user preferences, interacted content, and related concepts.
        """
        query = (
            f"MATCH (u:User {{id: '{user_id}'}})-[r]-(n) "
            "RETURN u, r, n LIMIT 25"
        )
        records = self._execute_query(query)

        nodes = []
        edges = []
        known_nodes = set()

        for record in records:
            for item in [record['u'], record['n']]:
                if item and item.id not in known_nodes:
                    props = dict(item)
                    nodes.append({
                        'id': props.get('id', str(item.id)),
                        'label': props.get('name', props.get('label', props.get('id', 'Unknown'))),
                        'type': list(item.labels)[0] if item.labels else 'Node'
                    })
                    known_nodes.add(item.id)
            
            rel = record['r']
            if rel:
                edges.append({
                    'source': str(rel.start_node.id),
                    'target': str(rel.end_node.id),
                    'label': rel.type
                })
        
        # Add a dummy user node if not found from query
        if not any(n['id'] == user_id for n in nodes):
            nodes.append({"id": user_id, "label": f"User: {user_id}", "type": "User"})

        return nodes, edges

    def add_content_to_graph(self, content_id: str, title: str, concepts: list[str]):
        """
        Adds content and links it to concepts in the knowledge graph.
        """
        create_content_query = (
            f"MERGE (c:Content {{id: '{content_id}'}}) "
            f"ON CREATE SET c.title = '{title}' "
            "RETURN c"
        )
        self._execute_query(create_content_query)

        for concept_name in concepts:
            create_concept_link_query = (
                f"MERGE (co:Concept {{name: '{concept_name}'}}) "
                f"MERGE (c:Content {{id: '{content_id}'}})-[:MENTIONS]->(co) "
                "RETURN c, co"
            )
            self._execute_query(create_concept_link_query)
        log.info(f"Content {content_id} added/linked to concepts in Neo4j.")

    def query_graph_for_qna(self, keywords: List[str]) -> List[Dict[str, Any]]:
        """
        Example: Query Neo4j for nodes/relationships related to keywords.
        """
        # This would be a more sophisticated Cypher query based on extracted entities
        # and semantic search results.
        query = (
            "MATCH (n)-[r]-(m) "
            "WHERE any(keyword IN $keywords WHERE toLower(n.name) CONTAINS toLower(keyword) OR toLower(m.name) CONTAINS toLower(keyword)) "
            "RETURN n, r, m LIMIT 10"
        )
        return self._execute_query(query, parameters={"keywords": keywords})


# Example usage (for local testing, not directly used by FastAPI)
if __name__ == "__main__":
    client = Neo4jClient("bolt://localhost:7687", "neo4j", "password")
    try:
        # Example: Add dummy data
        client._execute_query("MERGE (:User {id: 'user123', name: 'Alice'}) RETURN _")
        client._execute_query("MERGE (:Concept {name: 'Machine Learning'}) RETURN _")
        client._execute_query("MATCH (u:User {id: 'user123'}), (c:Concept {name: 'Machine Learning'}) MERGE (u)-[:INTERESTED_IN]->(c) RETURN _")
        client.add_content_to_graph("article-ml-1", "Introduction to ML", ["Machine Learning", "AI"])

        nodes, edges = client.get_user_graph_data('user123')
        print("Nodes:", nodes)
        print("Edges:", edges)

        qna_results = client.query_graph_for_qna(["Machine Learning"])
        print("Q&A Query Results:", qna_results)

    finally:
        client.close()
