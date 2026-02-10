use serde::{Deserialize, Serialize};
use std::fs;

#[derive(Debug, Serialize, Deserialize)]
struct StorePurchase {
    store_name: String,
    location: String,
    items: Vec<Item>,
    last_updated: String,
}

#[derive(Debug, Serialize, Deserialize)]
struct Item {
    id: i32,
    name: String,
    category: String,
    price_in_store: f64,
    in_stock: bool,
    quantity: i32,
    unit_type: String,
    expiry_date: Option<String>,
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    
    if args.len() < 2 {
        println!("Please provide JSON file path");
        std::process::exit(1);
    }

    let data = match fs::read(&args[1]) {
        Ok(content) => content,
        Err(e) => {
            println!("Error reading file: {}", e);
            std::process::exit(1);
        }
    };

    let store: StorePurchase = match serde_json::from_slice(&data) {
        Ok(s) => s,
        Err(e) => {
            println!("Error parsing JSON: {}", e);
            std::process::exit(1);
        }
    };

    // Verify items total value
    let mut total_value = 0.0;
    for item in &store.items {
        let cost = item.price_in_store * item.quantity as f64;
        println!("Item {}: {} - ${:.2}", item.id, item.name, item.price_in_store);

        if cost == 0.0 {
            println!("Cost cannot be 0. Exiting...");
            std::process::exit(1);
        }
        total_value += cost;
    }

    // Parser difference! Shouldn't be able to get more than $1000 from the previous checks in Golang.
    if total_value >= 1000.0 {
        let flag = fs::read_to_string("/app/flag.txt").expect("Flag file should exist");
        println!("Flag: {}", flag); 
        std::process::exit(0);
    } else {
        println!("Call succeeded but LESS than a thousand :(")
    }

    // Success!
    std::process::exit(0);
}