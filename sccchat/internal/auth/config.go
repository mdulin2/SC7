package auth

import "time"

// JWTConfig holds the configuration for JWT authentication
type JWTConfig struct {
	SecretKey     string
	TokenDuration time.Duration
}

// DefaultJWTConfig returns a default JWT configuration
func DefaultJWTConfig() JWTConfig {
	return JWTConfig{
		SecretKey:     "your-secret-key", // In production, this should be set via environment variables
		TokenDuration: time.Hour * 24,    // 24 hours
	}
}
