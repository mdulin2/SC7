import random 

'''
At a high level, there is a mathematical equation of the form y = secret + c1*x^1 + c2*x^2 + ... + cn * x^n
Give each user a point on this number line. For instance, plug in 1 for X.
The amount of coefficients is the amount of values that are required to solve the equation. This is 'n' up above. For most other things, this will be 't'.
The amount of points is the the 'n' in the t of n. 

Intuition
====================
The intuition is best thought about with a 2 of n. 
We need to reconstruct the curve to get back the original value.
A single point is NOT enough for a line. We have no idea about the slope. 
With two points, we DO have a slope. 
We're now able to see how it goes back across the 'x' axis. 

The 'n' part is the easiest - we can give out a million points if we want.
To increase the threshold, we just change the order of the curve. 
This will result in a lot more curvey points that aren't intuitive to understand. 
Regardless, the curve points can be reconstructed using Lagrange interpolation.

The math for reconstruction is pretty annoying and I don't get it though :) 
Maybe one day I'll come back here and reconstruct it.

This is done over a finite field in the real world. 
This is because the scale of the numbers, especially when using 1,2,3... 
is easy to learn lots of information about the system. With finite fields, 
this analysis becomes useless.

# https://en.wikipedia.org/wiki/Shamir%27s_secret_sharing
'''


'''
Generate random coefficients for the polynomial 
Threshold is the amount of values needed to reconstruct the secret.
-----
alg = secret + c1*x^1 + c2*x^2 + ... + cn * x^n
-----

Returns a list of coefficients [secret, c1, c2, ..., cn]
'''
def gen_values(secret, threshold, max_point=20):
    iterations = threshold - 1
    elements = [secret]  # Start with the secret as the first element
    for i in range(iterations):
        point = random.randint(1, max_point)
        elements.append(point) 
    return elements 

'''
'points' is a list of coefficients [secret, c1, c2, ..., cn]
'x' is the x value to evaluate the polynomial at.
This evaluates the polynomial at a given x using the coefficients.
Returns the y value. In reality, this is the coordinate (x, y) on the polynomial curve.
'''
def gen_polynomial(points, x):
    total = points[0]
    for i in range(1, len(points)):
        xi = points[i]
        total += xi * (x ** i)
    return total 

'''
coefficients is the list of coefficients [secret, c1, c2, ..., cn]
num_shares is the total number of shares to generate. Aka the 'n' in t of n.
parameters is a dict that can contain 'max_point' and 'p' (a prime number for modulus). Useful for increasing the difficulty of analysis.
'''
def gen_shares(coefficients, num_shares, parameters={"max_point": 20, "p": 101, "indexes": None}):
    # Distribute shares based on generated points
    shares = {}
    if(parameters.get("indexes") is not None):
        for idx in parameters["indexes"]:
            shares[idx] = gen_polynomial(coefficients, idx) % parameters["p"]
        return shares
    else: 
        for i in range(1, num_shares + 1):
            shares[i] = gen_polynomial(coefficients, i) 
            shares[i] = shares[i] % parameters["p"]  # Use a prime modulus to keep values manageable
        return shares

def print_coefficients(coefficients):
    coef_string = "" 
    for i in range(len(coefficients)):
        if i == 0:
            coef_string += f"{coefficients[i]}"
        else:
            coef_string += f" + {coefficients[i]}*x^{i}"
    print("Coefficients: " + coef_string)
    return coef_string

def print_shares(shares):
    print("Shares:")
    for x, y in shares.items():
        print(f"({x}, {y})")
    return shares

'''
Given a list of shares, reconstruct the secret using Lagrange interpolation.
The value to solve for is f(0), which is the secret. This is why there's a 
hardcoded 0 in the numerator below.
shares is a dict of x,y pairs. For instance, {1: 21, 2: 25, 3: 29}
p is the prime modulus used during share generation.

The algorithm is annoying to write out but the idea is that for each share, 
we compute its contribution to the secret. 
This is the summation of all the products multiplied by their y values.
The steps are broken down below.
'''
def solve_secret(shares, p):
    total = 0 

    '''
    The summation of all the products multiplied by their y values.
    '''
    # Do for all of the shares
    sorted_shares = sorted(shares.items())
    for share_turn_index in range(len(sorted_shares)):
        x0, y0 = sorted_shares[share_turn_index]

        numerator = 1
        denominator = 1
        '''
        The product of (0 - xi) / (x0 - xi) for all i != j
        '''
        for individual_share_index in range(0, len(shares)):
            if(individual_share_index == share_turn_index): # Don't want to evalulate on itself
                continue
            
            # Individual points from the share
            x, y = sorted_shares[individual_share_index]
            #print(f"{share_turn_index} :: 0 - {x} / {x0} - {x}")
            numerator *= (0 - x) # We want f(0), so we use 0 here.
            denominator *= (x0 - x)

        # Multiply the y value by the product from the previous step.
        # Must take the modular inverse of the denominator.
        # This is because we are working in a finite field.
        #print(y0)
        total += y0 * (numerator * pow(denominator,-1,p))
    return total % p


# Main function
def shamir_secret_sharing():
    secret = 2  #
    threshold = 3  # Minimum number of shares needed to reconstruct the secret
    num_shares = 5  # Total number of shares to generate
    coefficients = gen_values(secret, threshold)
    coefficients = [secret, 4]
    shares = gen_shares(coefficients, num_shares)

    shares = {1: 604110 , 5 : 494093, 7 : 472993, 11: 42541}

    print(shares)
    val = 0 
    val = solve_secret(shares, 695239)
    # TODO - seems annoying to do because it requires moving around polynomials...
    print(f"Reconstructed secret: {val} (should be {secret})")

if __name__ == "__main__":
    #schnorr_sig()
    #schnorr_sig()
    shamir_secret_sharing()
    #print(solve_secret({1: 1681, 5: 136902, 7: 48042, 11: 126717, 13: 140390, 34: 171047}, 695239))
    #secret = solve_secret({1: 694644, 2: 193470, 3: 486072, 4: 214429, 5: 498539, 6: 333252}, 695239)
    #print(secret) 
    #print(pow(secret, -1, 695239))