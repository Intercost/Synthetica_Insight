FROM golang:1.21-alpine AS builder

WORKDIR /app
COPY go.mod go.sum ./ 
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o summarization-service .

FROM alpine:latest
WORKDIR /app
COPY --from=builder /app/summarization-service .

EXPOSE 8004
ENTRYPOINT ["./summarization-service"]
