
### Hex 
Perform a hex decoding to ASCII string conversion. 
  
Flag: SC7{YourestilltheOneIWanTf0rL1f3Orleans}

### Binary 
Perform a binary decoding to ASCII string conversion. 
  
- SC7{IsThisWhatYouWant?}

### Base64 
Perform a base64 decoding to ASCII string conversion. 

- SC7{ItsAllAboutThatBaseAboutthatBas3NoPlaintext?}


### Hash
In all likelihood, this would go to a SHA2 or SHA3 hash. Unlike the previous encodings, hashes are one-way functions. This means that it's not trivial to go backwards. The students should figure out that this is a 256-bit hashing function. 
  
So, instead, some brute forcing on the string needs to be done. This can either be done via a customized word brute forcing script or something online. In the case of this word, which is very small, the website `https://crackstation.net/` works to get the data from the hash. 
  
Flag: BACON
