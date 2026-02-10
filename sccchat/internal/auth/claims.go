package auth

import (
	"github.com/dgrijalva/jwt-go"
)

// Claims represents the JWT claims with custom fields
type Claims struct {
	// Standard JWT claims (exp, iat, etc.)
	jwt.StandardClaims
}
