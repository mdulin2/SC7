
## Solution 1 - What's My Name?
- The name is the only alphabetic characters on the card. You can solve it using this. 
- Or, you can be *strict* on the format. If you look up the Wikipedia article on credit card formats or the opensecurityresearch blog post, you will find a complete picture of the format. 
- On the format, the data between the 1st and 2nd seperator (^) is the name, which is `NORRIS/CHUCK`. The `/` is a seperator for last and first name. 
- The flag is a combination of these two with a dash in it. 
- Flag: CHUNK-NORRIS

## Solution 2 - What's Your Card Number? 
- This requires knowing the format in order to solve. The Wikipedia article on *digital cards* at https://en.wikipedia.org/wiki/Digital_card is good enough for this challenge. The format of a credit card starts with a starting character (;) then a `B` for the format code of bank. 
- After this information but before the name is the card number. It is a 16 digit code. The code itself is the flag. It can also be found as the first entry on track 2. 
- Flag: 4612587958933481


## Solution 3 - What's the Service Code?
- This requires knowing the format in order to solve. The Wikipedia article on *digital cards* at https://en.wikipedia.org/wiki/Digital_card is good enough for this challenge.
- After the name seperator on track 1 or after the `=` on track 2 is a chunk of numbers. The next four numbers (2311) are the expiration date. The next **three** are the service code. 
- Flag: 200

## Solution 4 - Less Security
- - This requires knowing the format in order to solve. The Wikipedia article on *digital cards* at https://en.wikipedia.org/wiki/Digital_card is good enough for this challenge.
- The *service code* holds the level of security necessary for the card. Each digit of the code is used for different settings of the card. 
- The first digit is the *interchange* or location where the card can be used at. Additionally, it has requirements on the *technology* requirements. The second digit is the authorization processing. The third digit are what the card may be used for, such as ATMs, PIN requirements and other things.
- The code on the challenge is **200**. This states that an *international interchange with an IC chip* for the first digit, a normal processing for the second digit and no restictions but requires a PIN for everything. The second digit is fine as is but the other two need to change.
- The first digit cannot be 2 or 6 because we want to be able to use the magstripe, so it must be 1 or 5. The third digit has a PIN on it. So, we want to change this to NOT need a PIN. **1** is the only option, since all others have restrictions we don't like or may require a PIN. 
- Flag: 101 is ideal. Or, matches with the regex `[15][024][1]`. 

## Solution 5 - What's Missing? 
- So far, we have seen the card number and expiration date. When using a card on Amazon, one other piece of information is needed; this information, lives on the back of the card: `CVV` number. 
- The hints tell us that it's NOT in the official format and it's NOT the zip code. So, it must be the CVV. 
- Flag: CVV
