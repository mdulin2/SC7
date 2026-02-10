package web

import (
	"embed"
)

//go:embed index.html
var HTMLContent embed.FS
