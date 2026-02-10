FROM golang:1.24-alpine3.21 AS builder

# Set destination for COPY
WORKDIR /app

# Download Go modules
COPY go.mod go.sum ./
RUN go mod download

# Copy the source code. Note the slash at the end, as explained in
# https://docs.docker.com/reference/dockerfile/#copy
COPY . ./

# Build
RUN GOOS=linux GOARCH=${TARGETARCH} go build ./cmd/sccchat

# Deploy the application binary into a lean image
FROM alpine:3.21 AS runner

COPY --from=builder /app/sccchat /usr/local/bin/sccchat

EXPOSE 8080

ENTRYPOINT ["/usr/local/bin/sccchat"]
