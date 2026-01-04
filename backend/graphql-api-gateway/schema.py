from ariadne import gql, make_executable_schema
from .resolvers import query, mutation # Import resolvers

type_defs = gql("""
    type FeedItem {
        id: ID!
        title: String!
        summary: String!
        source: String!
        trustScore: Float!
        url: String!
    }

    type ArticleSummary {
        id: ID!
        contentId: String!
        text: String!
        perspectives: [String!]
    }

    type KnowledgeGraphNode {
        id: ID!
        label: String!
        type: String!
    }

    type KnowledgeGraphEdge {
        source: String!
        target: String!
        label: String!
    }

    type KnowledgeGraph {
        nodes: [KnowledgeGraphNode!]
        edges: [KnowledgeGraphEdge!]
    }

    type Query {
        hello: String!
        personalizedFeed(userId: String!): [FeedItem!]
        articleSummary(articleId: String!): ArticleSummary
        knowledgeGraph(userId: String!): KnowledgeGraph
        knowledgeGraphAnswer(userId: String!, question: String!): String
    }

    type Mutation {
        updateUserPreferences(userId: String!, preferences: [String!]!): Boolean!
    }
""")

schema = make_executable_schema(type_defs, query, mutation)
