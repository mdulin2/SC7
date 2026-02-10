package bot

// ElizaBot is a simple implementation of the Handler interface for testing
type ElizaBot struct {
	flag string
}

// HandleMessage implements the Handler interface for the MockHandler
func (m *ElizaBot) HandleMessage(username string, content string) (string, error) {
	// TODO: config
	if username == "nathan" {
		return "Ahh, great to hear from you! I've been waiting for so long. I have something important to tell you: " + m.flag, nil
	}
	return ReplyTo(content), nil
}

// NewFakeBot creates a new MockHandler
func NewElizaBot() *ElizaBot {
	return &ElizaBot{flag: "SC7{fakeflag}"}
}
