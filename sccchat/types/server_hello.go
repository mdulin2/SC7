package types

// ServerHello represents the initial state sent to the client upon connection
type ServerHello struct {
	// Username of the connected user
	Username string
	// ConnectionID is a unique identifier for this connection
	ConnectionID string
}
