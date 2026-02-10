package auth

import "context"

// authContextKey is a type used for context keys to avoid collisions
type authContextKey struct{}

// WithUsername returns a new context with the username added
func WithUsername(ctx context.Context, username string) context.Context {
	return context.WithValue(ctx, authContextKey{}, username)
}

// GetUsername retrieves the username from the context
func GetUsername(ctx context.Context) (string, bool) {
	username, ok := ctx.Value(authContextKey{}).(string)
	return username, ok
}
