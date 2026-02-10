package websocket

import (
	"log"
	"net/http"
	"time"

	"sccchat/internal/auth"
	"sccchat/internal/bot"
	"sccchat/types"

	"github.com/gorilla/websocket"
)

var upgrader = websocket.Upgrader{
	ReadBufferSize:  1024,
	WriteBufferSize: 1024,
	CheckOrigin: func(r *http.Request) bool {
		// Allow all origins in this example
		// In production, you would restrict this to trusted origins
		return true
	},
}

// Client represents a websocket client connection
type Client struct {
	conn *websocket.Conn
	b    *bot.ElizaBot

	username string
}

// ServeWs handles websocket requests from clients
func ServeWs(w http.ResponseWriter, r *http.Request, botHandler bot.Handler, jwtConfig auth.JWTConfig) {
	// Upgrade the HTTP connection to a WebSocket connection
	conn, err := upgrader.Upgrade(w, r, nil)
	if err != nil {
		log.Println("Error upgrading connection:", err)
		return
	}
	defer func() {
		conn.Close()
	}()
	conn.SetReadLimit(4096) // Max message size
	conn.SetPongHandler(func(string) error {
		conn.SetReadDeadline(time.Now().Add(60 * time.Second))
		return nil
	})

	var clientHello types.ClientHello
	conn.SetReadDeadline(time.Now().Add(10 * time.Second))
	if err := conn.ReadJSON(&clientHello); err != nil {
		log.Println("Error receiving client hello:", err)
		conn.WriteControl(websocket.CloseMessage,
			websocket.FormatCloseMessage(
				websocket.CloseInvalidFramePayloadData,
				"failed to unmarshal message payload",
			),
			time.Now().Add(10*time.Second),
		)
		return
	}

	// validate the JWT
	username, err := auth.ValidateToken(clientHello.Token, jwtConfig)
	if err != nil {
		log.Println("Error validating token", err)
		return
	}

	// Send initial state to the client
	serverHello := types.ServerHello{
		Username:     username,
		ConnectionID: conn.RemoteAddr().String(),
	}

	conn.SetWriteDeadline(time.Now().Add(10 * time.Second))
	if err := conn.WriteJSON(&serverHello); err != nil {
		log.Println("Error sending server hello:", err)
		return
	}

	for {
		var clientMsg types.ClientMessage
		conn.SetReadDeadline(time.Now().Add(60 * time.Second))
		err := conn.ReadJSON(&clientMsg)
		if err != nil {
			if websocket.IsUnexpectedCloseError(err, websocket.CloseGoingAway, websocket.CloseAbnormalClosure) {
				log.Printf("Error reading message: %v", err)
			}
			conn.WriteControl(websocket.CloseMessage,
				websocket.FormatCloseMessage(
					websocket.CloseInvalidFramePayloadData,
					"failed to unmarshal message payload",
				),
				time.Now().Add(10*time.Second),
			)
			return
		}

		// Forward the message to the bot
		// This is the vulnerability. HandleMessage should use c.username, which was validated
		// from the signed JWT. However instead, it uses "clientMsg.Username", which could be
		// anything the client sends.
		botResponse, err := botHandler.HandleMessage(clientMsg.Username, clientMsg.Content)
		if err != nil {
			log.Printf("Error handling message by bot: %v", err)
			continue
		}

		// Create and send the bot's response
		serverMsg := types.ServerMessage{
			Sender:    "eliza",
			Content:   botResponse,
			Timestamp: time.Now().Format(time.RFC3339),
		}

		conn.SetWriteDeadline(time.Now().Add(10 * time.Second))
		if err := conn.WriteJSON(&serverMsg); err != nil {
			log.Printf("Error marshaling server message: %v", err)
			continue
		}
	}
}

// Handler creates and returns a new WebSocket handler with JWT validation
func Handler(jwtConfig auth.JWTConfig) http.Handler {
	b := bot.NewElizaBot()
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		ServeWs(w, r, b, jwtConfig)
	})
}
