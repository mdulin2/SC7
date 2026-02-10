package auth

import (
	"time"

	"github.com/dgrijalva/jwt-go"
)

// GenerateToken creates a new JWT token for a user
func GenerateToken(username string, config JWTConfig) (string, error) {
	expirationTime := time.Now().Add(config.TokenDuration)
	claims := &Claims{
		StandardClaims: jwt.StandardClaims{
			Subject:   username,
			ExpiresAt: expirationTime.Unix(),
			IssuedAt:  time.Now().Unix(),
		},
	}

	token := jwt.NewWithClaims(jwt.SigningMethodHS256, claims)
	tokenString, err := token.SignedString([]byte(config.SecretKey))
	if err != nil {
		return "", err
	}

	return tokenString, nil
}
