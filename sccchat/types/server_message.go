package types

// ServerMessage represents a message sent from the server to the client
type ServerMessage struct {
	// Sender can be "bot" or username of another user
	Sender string
	// Content of the message
	Content string
	// Timestamp of when the message was sent (in RFC3339 format)
	Timestamp string
}
