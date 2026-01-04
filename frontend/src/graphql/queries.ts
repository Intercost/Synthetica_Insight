import { gql } from '@apollo/client';

export const GET_PERSONALIZED_FEED = gql`
  query GetPersonalizedFeed($userId: String!) {
    personalizedFeed(userId: $userId) {
      id
      title
      summary
      source
      trustScore
      url
    }
  }
`;

export const GET_ARTICLE_SUMMARY = gql`
  query GetArticleSummary($articleId: String!) {
    articleSummary(articleId: $articleId) {
      id
      contentId
      text
      perspectives
    }
  }
`;

export const GET_KNOWLEDGE_GRAPH = gql`
  query GetKnowledgeGraph($userId: String!) {
    knowledgeGraph(userId: $userId) {
      nodes {
        id
        label
        type
      }
      edges {
        source
        target
        label
      }
    }
  }
`;

export const ASK_KNOWLEDGE_GRAPH = gql`
  query AskKnowledgeGraph($userId: String!, $question: String!) {
    knowledgeGraphAnswer(userId: $userId, question: $question)
  }
`;