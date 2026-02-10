## Shamir Secrets

### Build Me a Secret
Imagine, you have a pincode for your house. You hope to remember it but want to have a backup plan just in case. You want to give the code to a friend but are worried they'll use the house when you're away. What if we could give the secret to two people and they can only get in the house if they both decide to? Welcome to Shamir Secret Sharing (SSS)! Using math, we can *split* the secret into multiple portions to make it only recoverable at a certain threshold. It can be 2 out of 2, 2 out of 3 or even 17 out of 193.

This challenge is about learning the math behind Shamir Secret Sharing. To solve the challenge, you must take a secret and *split* it into multiple portions using SSS. You will be given a functional equation and be responsible for generating a valid `share` or portion of this.

### Recover Me a Secret 
Now that you can *generate* the secret, it's time to *recover* the secret as well. Visually, this is simple for a 2 out of 3 recovery - just draw a straight line through the X axis. To do this with larger values, you will need to perform [Lagrange interpolation](https://en.wikipedia.org/wiki/Lagrange_polynomial) though.

Hints: 
- Solve for zero. We want to cancel out all of the polynomials to recover the constant value, that is the secret.
- The values are over modulo in a finite field. Doing division may require calculating the multiplicative inverse :)

### Hack Me a Secret 
Your friend wants to share a secret with you and some friends. He's got a twist though - you are able to specify the 'X' coordinate of the point you are generating. Can you recover the secret? 

Hint: Think of edge cases of the algorithm.

### Hack Me a Secret II (Unused at Event) 
Your friend is angry about the first time but is willing to give you a second chance. He wants to share a secret with you and some friends. You are able to specify the 'X' coordinate of the point you are generating. However, he fixed the bug in the first program. Can you still recover the secret? 

Hint: Think of similar edge cases ;) 





