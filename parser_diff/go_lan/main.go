package main

import (
	"encoding/json"
	"fmt"
	"os"
)

type StorePurchase struct {
	StoreName   string `json:"store_name"`
	Location    string `json:"location"`
	Items       []Item `json:"items"`
	LastUpdated string `json:"last_updated"`
}

type Item struct {
	ID           int     `json:"id"`
	Name         string  `json:"name"`
	Category     string  `json:"category"`
	PriceInStore float64 `json:"price_in_store"`
	InStock      bool    `json:"in_stock"`
	Quantity     int     `json:"quantity"`
	UnitType     string  `json:"unit_type"`
	ExpiryDate   string  `json:"expiry_date,omitempty"`
}

func main() {
	if len(os.Args) < 2 {
		fmt.Println("Please provide JSON file path")
		os.Exit(1)
	}

	data, err := os.ReadFile(os.Args[1])
	if err != nil {
		fmt.Printf("Error reading file: %v\n", err)
		os.Exit(1)
	}

	var store StorePurchase
	err = json.Unmarshal(data, &store)
	if err != nil {
		fmt.Printf("Error parsing JSON: %v\n", err)
		os.Exit(1)
	}

	// Perform verification on all of the items
	// Ensure we don't go over $1000 in value
	total_value := float64(0)
	for _, item := range store.Items {
		cost := item.PriceInStore * float64(item.Quantity)
		fmt.Printf("Item %d: %s - $%.2f\n", item.ID, item.Name, item.PriceInStore)

		if cost == 0 {
			fmt.Println("Cost cannot be zero. Exiting...")
			os.Exit(1)
		}
		total_value += cost
	}

	if total_value >= 1000 {
		fmt.Printf("Value of %f >= 1000. FAILED.", total_value)
		os.Exit(1)
	}

	// Success!
	os.Exit(0)
}
