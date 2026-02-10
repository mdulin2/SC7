from shamir import gen_values, gen_shares, print_coefficients, gen_polynomial, print_shares
import random


def main():
    print("""Welcome to Shamir's Secret Sharing Challenge #2!
This challenge has you RECONSTRUCT the secret given a set of shares.
It will start with smaller numbers and work up to larger ones until you have done it. 
secret + c1*x^1 + c2*x^2 + ... + cn * x^n % p
-------------------------------------------------------------
If we want to reconstruct the secret, we need at least t shares, known 
as the threshold. This is done using Lagrange interpolation. For each 
order of the polynomial, we need at least t-1 points to reconstruct the polynomial.
-------------------------------------------------------------
Example: 2 out of 3 scheme. We need 2 shares to reconstruct the secret. 
Coefficients are: [2, 4], where the secret is 2. The modulus p is 101.
We can generate shares for x = 1, 2, 3:
- x=1: 2 + 4*1 = 6 % 101 = 6
- x=2: 2 + 4*2 = 10 % 101 = 10
-----------------------------------------------------
The secret is the constant term, which is 2. In a 2D plane, we can reconstruct the line using any 2 points.
A single point gives us no idea of the slope. Two points give us a line.
What is the point where x=0? That is the secret! In this case, 
it is 2 and can easily be seen on a graph. Check out this Desmos graph to understand better: https://www.desmos.com/calculator/rdcqoo4rbe
           
In high order polynomials, we need more points to reconstruct the curve accurately. The algorithm 
is called Lagrange interpolation and this will need to be used. Always solve for f(0) to get the secret
and watch out for the need for the modular multiplicative inverse when dividing in modular arithmetic. 
https://en.wikipedia.org/wiki/Lagrange_polynomial
------------------------------------------------------------
Example Lagrange Interpolation solves for 0:
Given points (1, 6) and (2, 10) from the example above, we can reconstruct the polynomial as follows:
secret = y0 * ((0 - x1) / (x0 - x1)) + y1 * ((0 - x0) / (x1 - x0))
secret = (((0 - 2) / (1 - 2)) * 6 + 10 * ((0 - 1) / (2 - 1))) % 101 = 2
          
NOTE: The '/' is NOT normal division. It is modular multiplicative inverse division. 
In this case, the numbers won't out though. Let's use a more complex example with modulus.
-------------------------------------------------------------
Given points (1, 6) and (3, 10) with modulus 101, we reconstruct the secret as follows:

secret = y0 * ((0 - x1) * inverse(x0 - x1)) + y1 * ((0 - x0) * inverse(x1 - x0)) mod 101

Substitute the values:

secret = 6 * ((0 - 3) * inverse(1 - 3)) + 10 * ((0 - 1) * inverse(3 - 1)) mod 101

Evaluate numerator and denominator using negative numbers:

First term numerator: 0 - 3 = -3
First term denominator: 1 - 3 = -2

Second term numerator: 0 - 1 = -1
Second term denominator: 3 - 1 = 2

Compute multiplicative inverses modulo 101:

inverse(-2 mod 101) = inverse(99) = 50 because -2 * 50 ≡ 1 mod 101
inverse(2 mod 101) = 51 because 2 * 51 ≡ 1 mod 101

Replace division with multiplication by inverse:

First term: -3 * 50 = -150 → -150 mod 101 = 52
Multiply by y0: 52 * 6 = 312 → 312 mod 101 = 9

Second term: -1 * 51 = -51 → -51 mod 101 = 50
Multiply by y1: 50 * 10 = 500 → 500 mod 101 = 96

Add the terms: 9 + 96 = 105 → 105 mod 101 = 4

Recovered secret = 4
-------------------------------------------------------------

Now, it's your turn! Reconstruct the secret given the shares you are given.
""")
    
    # First one is easy. Static numbers. 
    #gen_shares([17, 4], 3, parameters={"p": 101})  # 2 out of 3 scheme
    parameters = [
        {"p": 101, "threshold": 2, "num_shares" : 3, "coefficients": [19, 4], "reject_size" : 0}, # Basic
        {"p": 101, "threshold": 2, "num_shares" : 3, "coefficients": [45, 98], "reject_size" : 0}, # Modulus
        {"p": 991, "threshold": 3, "num_shares" : 5, "coefficients": [101, 257, 400], "reject_size" : 0}, # 3 out of 5
        {"max_point" : int(695239/3), "p": 695239, "threshold": 3, "num_shares" : 3, "reject_size" : 2},  # Larger numbers
        {"max_point" : int(695239/3), "p": 695239, "threshold": 4, "num_shares" : 6, "reject_size" : 2, "indexes": [1,5,7,11]},  # Larger numbers
        #{"max_point" : int(695239/3), "p": 695239, "threshold": 6, "num_shares" : 10, "reject_size" : 5, "indexes" : [1, 5, 7, 11, 13, 34, 35, 36, 37, 1000]} # Huge amount of coefficients.
    ]

    for i in range(0, len(parameters)):
        print(f"\n--- Challenge {i+1}/{len(parameters)} ---")
        if("coefficients" not in parameters[i] ):
            # Generate 
            secret = random.randint(1, parameters[i]['max_point'])
            coeff = gen_values(secret, parameters[i]['threshold'], parameters[i].get("max_point"))
            parameters[i]['coefficients'] = coeff
    
        print("Given the following parameters, recover the secret.")
        print(f"Threshold: {parameters[i]['threshold']}, Num Shares: {parameters[i]['num_shares']}, Modulus p: {parameters[i]['p']}")
        shares_all = gen_shares(parameters[i]['coefficients'], parameters[i]['num_shares'], parameters[i])
        shares_all_list = list(shares_all.items())
        shares_shown = shares_all_list[:parameters[i]['threshold']] # Only need threshold number of shares to reconstruct the secret.

        print_shares(dict(shares_shown))

        secret = int(input("Secret:"))

        if(secret != parameters[i]["coefficients"][0]):
            print(f"Incorrect secret. Secret is { parameters[i]["coefficients"][0]}, but got {secret}. Try again.")
            return 
        else:
            print(f"Correct! The Secret is {secret}.")
    
    # Print the flag from /flags/flag2.txt
    try:
        with open('/flags/flag2.txt', 'r') as f:
            flag = f.read().strip()
            print(f"Flag: {flag}")
    except Exception as e:
        print(f"Error reading flag: {e}")

    print("Congratulations! You have successfully generated valid shares for all challenges.")
main()