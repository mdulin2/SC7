This challenge is a simple instant message application with a backend server and a web client. In the normal flow, the client "logs in" by hitting `/api/login` and receives a JWT. Then, it connects to `/api/ws` and uses the token to start a session. Each time the client sends a message, it also includes the username of the current user, even though the user's identity was already asserted with the JWT. In these subsequent messages, the username isn't validated against the token.

The student should figure out the message payload shape by observing the messages sent back and forth while chatting with the bot. Use the browser web inspector to look at the WebSocket messages.

Solution:
1. Hit the login endpoint to get a token. The username here can be any username.
2. Open a WebSocket connection.
3. Send client hello with the token from step 1.
4. Send message with username "nathan". This exploits the IDOR vulnerability.
5. The bot will respond with the flag.
