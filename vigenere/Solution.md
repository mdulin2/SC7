## Vigenere Cipher Solution 
The encryption/decryption with the cipher is the same as the cesar cipher. Assign each character a number and use the *key* to rotate the number to the right for encryption and to the left for decryption. The alphabet is A-Z,0-9 in this order. If you wrap around, then go back to the beginning of the character set. 

For instance, B would be 1 and D is 3. If the key was D, we would do 1 + 3 = 4 for 'E'. If you encrypt 9 with 'D' this would wrap around to 'C'. 

To get the plaintext, you need two out of three things: plaintext, key and ciphertext. The *crib* is a likely part of the plaintext. With the crib and the ciphertext, we can attempt to find the key using brute force.

By taking fixed sized sections of the ciphertext and decrypting it using the crib of `ComputerCrime`, you can to find the key. Take groups of 13 iteratively increasing and try to decrypt with `ComputerCrime`. Manually review the text. Most of it will be garbage but you'll notice that close to the top is `HappyBirthday`. This is the key. 

For example, let's take the beginning string of `VKPDYOWA0LUOB`. Use the `decrypt()` function with the key of the crib `ComputerCrime` to produce `T6DYE5STY4MC7`. This is not a real word and hence isn't the key. The ciphertext `JO14IUM8VYLM2` decrypted with the crib `ComputerCrime` will output the key.

Use the Python code to run the Vigenere cipher with that key to decrypt the data. At the bottom should be a string similar to `SC7CODEBREAKING4ALIFETIMEEEZZ`. This, or some combination, should be the flag. 

Flag: SC7{CODEBREAKING4ALIFETIMEEEZZ}