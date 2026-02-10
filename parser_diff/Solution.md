## Solution 
The name of the challenge says it all: *parser differential*. The goal is to find a difference between the Golang and Rust parsers that can get the total cost of the store visit to be different. 
  
In Golang, the JSON parser is case **in**sensitive. In Rust, it's case sensitive (no in). Golang will also handle *duplicate keys* but just use the last one. Rust errors on duplicate keys.
  
Putting these all together, we can put the following into the JSON: 
            "price_in_store": 100000,
            "PRICE_IN_STORE": 100,
Golang will parse this as $100 because `PRICE_IN_STORE` is valid for the field and it takes the last valid entry. Since Rust is case sensitive, it will use $100000. Now, the value is less than $1000 in Golang yet bigger than $1000 in Rust. The parser differential has been found!

Flag: SC7{Sn4k3_C4s3_G0_BrRRrr}