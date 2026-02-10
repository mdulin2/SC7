## Overview 
- The *magstripe* (black bar on the back of the card) holds data that can easily be read. Have you ever wondering what's actually in this data? Now is your chance to learn! 
- For this series of challenges, you will be reverse engineering the credit card format in order to get data off it. The challenge comes with a file that is the same for the entire series. 


## Challenge Ideas
- Name
- Card number
- Service Code
- What's the missing data from the card you'd expect to see?

- http://web.archive.org/web/20120222023259/http://blog.opensecurityresearch.com/2012/02/deconstructing-credit-cards-data.html
- https://www.magtek.com/content/documentationfiles/d99800004.pdf


## Challenge 1 - Whats Your Name
- Whats the name on the card? Use the format `first-last` for the flag. 

## Challenge 2 - Whats Your Card Number? 
- What is the Primary Account Number (PAN) on the card? Should be 16 digits with no other formatting inside of it.

## Challenge 3 - Whats the Service Code on the Card? 
- Each card has a *service code* or set of requirements that must be met encoded into the card. What is this value?

## Challenge 4 - Less Security
- Lets remove security features of this, shall we!? 
- *Remove* the requirement for a PIN on the card. Additionally, remove the *upgrade* to use an IC chip where feasible.
- The new PIN should not require a PIN AND should not require an upgrade to the IC chip. 

## Challenge 5 - Whats Missing? (Unused at Event) 
- What information is missing from the card in the card data that makes it unusable without more information? You only get 2 answers on this so chose *wisely*. 
- Hint: If it's not in the official format, I'm not counting it as part of the data... so, the discretionary data section doesn't count.
- Hint: This is NOT the zip code.
- Hint: Should be one word and is an acroynm.
