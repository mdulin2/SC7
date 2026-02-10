package bot

// FakeBot is a simple implementation of the Handler interface for testing
type FakeBot struct{}

// HandleMessage implements the Handler interface for the MockHandler
func (m *FakeBot) HandleMessage(username string, content string) (string, error) {
	return "I am a mock bot. The real bot implementation will be added later. You said: " + content, nil
}

// NewFakeBot creates a new MockHandler
func NewFakeBot() *FakeBot {
	return &FakeBot{}
}
