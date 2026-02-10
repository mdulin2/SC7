package main

import (
	"encoding/json"
	"flag"
	"log"
	"net/http"
	"os"

	"sccchat/internal/auth"
	"sccchat/internal/websocket"
	"sccchat/types"
	"sccchat/web"

	"github.com/rs/cors"
)

func main() {
	var (
		addr      = flag.String("addr", ":8080", "HTTP service address")
		jwtSecret = flag.String("jwt-secret", "", "JWT secret key (leave empty to use environment variable)")
	)
	flag.Parse()

	// Configure JWT
	jwtConfig := auth.DefaultJWTConfig()
	if *jwtSecret != "" {
		jwtConfig.SecretKey = *jwtSecret
	} else if envSecret := os.Getenv("JWT_SECRET"); envSecret != "" {
		jwtConfig.SecretKey = envSecret
	}

	wsHandler := websocket.Handler(jwtConfig)

	corsMiddleware := cors.New(cors.Options{
		AllowedOrigins:   []string{"*"}, // Adjust in production
		AllowedMethods:   []string{"GET", "POST", "OPTIONS"},
		AllowedHeaders:   []string{"Accept", "Content-Type", "Content-Length", "Accept-Encoding", "Authorization"},
		AllowCredentials: true,
	})

	// Setup HTTP server
	mux := http.NewServeMux()

	mux.Handle("/", http.FileServerFS(web.HTMLContent))

	mux.Handle("/api/ws", wsHandler)
	mux.HandleFunc("GET /api/health", func(w http.ResponseWriter, r *http.Request) {
		w.WriteHeader(http.StatusOK)
		w.Write([]byte("OK"))
	})
	mux.HandleFunc("POST /api/login", func(w http.ResponseWriter, r *http.Request) {
		var loginRequest types.LoginRequest
		defer r.Body.Close()
		decoder := json.NewDecoder(r.Body)
		if err := decoder.Decode(&loginRequest); err != nil {
			http.Error(w, "Invalid JSON format", http.StatusBadRequest)
			return
		}

		// TODO: config
		if loginRequest.Username == "nathan" {
			http.Error(w, "user \"nathan\" is not allowed to login", http.StatusUnauthorized)
			return
		}

		token, err := auth.GenerateToken(loginRequest.Username, jwtConfig)
		if err != nil {
			http.Error(w, err.Error(), http.StatusInternalServerError)
			return
		}

		loginResponse := types.LoginResponse{
			Token: token,
		}

		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(loginResponse)
	})

	// Start server
	log.Printf("Starting server on %s", *addr)
	log.Fatal(http.ListenAndServe(*addr, corsMiddleware.Handler(mux)))
}
