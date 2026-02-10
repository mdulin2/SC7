## Parser Differentials 
In this challenge, there are two JSON parsers being used: Golang and Rust. The Golang parser is doing the *verification* of the values and the Rust code is *using* them. 

To get the flag, pass in JSON that looks like you're spending *less than* $1000 dollars at the store in Golang but in the Rust it should spend *greater than* $1000. Here's example JSON to start with: 

```json
{
    "store_name": "Cyber Market",
    "location": "789 Binary Boulevard",
    "items": [
        {
            "id": 1,
            "name": "Quantum CPU",
            "category": "Hardware",
            "price_in_store": 100000,
            "in_stock": true,
            "quantity": 3,
            "unit_type": "unit",
            "expiry_date": "2025-01-01"
        },
        {
            "id": 2,
            "name": "Neural Network Kit",
            "category": "AI Tools",
            "price_in_store": 299.99,
            "in_stock": false,
            "quantity": 1,
            "unit_type": "set",
            "expiry_date": null
        }
    ],
    "last_updated": "2024-01-15T16:20:00Z"
}
```

Connect via SSH to XXXXXXX with the username `diff` and no password. Have fun!

Hint: 
* Before entering the JSON, you'll need to remove all newlines.
* https://github.com/golang/go/discussions/63397