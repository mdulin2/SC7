package bot

// Handler defines the interface for bot message handling
type Handler interface {
	// HandleMessage processes a message from a user and returns the bot's response
	// The username parameter identifies which user sent the message
	// The content parameter is the text message sent by the user
	// Returns the bot's response message and any error that occurred
	HandleMessage(username string, content string) (string, error)
}
