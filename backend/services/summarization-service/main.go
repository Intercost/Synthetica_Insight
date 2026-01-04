package main

import (
	"encoding/json"
	"fmt"
	"log"
	"os"
	"time"

	"github.com/gofiber/fiber/v2"
	"github.com/gofiber/fiber/v2/middleware/logger"
)

type SummarizationRequest struct {
	ContentID string `json:"contentId"`	// ID of the content to summarize (e.g., from MongoDB)
	RawText   string `json:"rawText"`
}

type SummarizationResponse struct {
	ID          string   `json:"id"`
	ContentID   string   `json:"contentId"`
	Text        string   `json:"text"`
	Perspectives []string `json:"perspectives"`
}

// simulateSummarize calls an external (e.g., Python ML) service or uses an in-Go ML library.
// For this example, it generates a dummy summary and perspectives.
func simulateSummarize(rawText string) (string, []string) {
	// In a real application, this would involve:
	// 1. Making an HTTP request to a Python service running a Transformer model (e.g., FastAPI/Flask + Hugging Face).
	// 2. Or using a Go-native ML library if suitable (less common for complex NLP).
	// 3. Potentially retrieving cached summaries from a database.

	// Dummy summarization logic
	maxLength := 200
	if len(rawText) < maxLength {
		maxLength = len(rawText)
	}
	summary := fmt.Sprintf("%s... [This is an AI-generated summary from Go. Full ML processing would happen in a specialized service.]", rawText[:maxLength])

	// Dummy multi-perspectives
	perspectives := []string{
		"Viewpoint A: Emphasizes economic impact.",
		"Viewpoint B: Focuses on social implications.",
		"Viewpoint C: Highlights ethical considerations.",
	}

	return summary, perspectives
}

func main() {
	app := fiber.New()

	app.Use(logger.New())

	app.Get("/health", func(c *fiber.Ctx) error {
		return c.JSON(fiber.Map{"status": "ok", "service": "summarization-service"})
	})
	
	// Example endpoint to get a summary for a given article ID (simulated fetching raw text)
	app.Get("/summarize/:articleId", func(c *fiber.Ctx) error {
		articleID := c.Params("articleId")
		log.Printf("Received request for article ID: %s", articleID)

		// Simulate fetching raw text content from a content store (e.g., MongoDB, S3)
		// In a real app, this would be an actual DB call or inter-service communication.
		dummyRawText := "The quick brown fox jumps over the lazy dog. This is a very long sentence to simulate an article content. Synthetica Insight aims to solve information overload by providing concise and unbiased summaries. Machine learning models like BERT and GPT are crucial for this task, enabling advanced natural language understanding and generation. The platform also focuses on detecting algorithmic bias and providing trust scores for various sources, which is a significant challenge in the current information landscape. Furthermore, it builds a personalized knowledge graph, making research and learning more interactive and efficient for users." 

		summary, perspectives := simulateSummarize(dummyRawText)

		response := SummarizationResponse{
			ID:          fmt.Sprintf("summary-%s", articleID), // Unique ID for the summary
			ContentID:   articleID,
			Text:        summary,
			Perspectives: perspectives,
		}
		return c.JSON(response)
	})

	// Endpoint to directly receive raw text and return a summary (useful for internal calls/tests)
	app.Post("/summarize", func(c *fiber.Ctx) error {
		req := new(SummarizationRequest)
		if err := c.BodyParser(req); err != nil {
			return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": err.Error()})
		}

		if req.RawText == "" {
			return c.Status(fiber.StatusBadRequest).JSON(fiber.Map{"error": "rawText is required"})
		}
		log.Printf("Received raw text for summarization (first 50 chars): %s...", req.RawText[:50])

		summary, perspectives := simulateSummarize(req.RawText)

		response := SummarizationResponse{
			ID:          fmt.Sprintf("summary-%d", time.Now().UnixNano()),
			ContentID:   req.ContentID, // Might be empty if not provided
			Text:        summary,
			Perspectives: perspectives,
		}
		return c.JSON(response)
	})


	port := os.Getenv("PORT")
	if port == "" {
		port = "8004"
	}

	log.Fatal(app.Listen(fmt.Sprintf(":%s", port)))
}
