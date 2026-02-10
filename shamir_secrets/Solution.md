## Shamir Secrets

### Build Me a Secret
The formula for generating points is `y = secret + c1*x^1 + c2*x^2 + ... + cn * x^n % p`. The 'point' given back to the user is the above formula plugged in with an 'X' value and the corresponding 'y' value. For instance, `19 + 4*x^1 % 101` with an `X` coordinate of 1 would be `23`. The full coordinate for the answer is `1,23`.

As the questions get going and the numbers get bigger. The only difference is that the `x` value will have a minimum amount and will no longer be able to be 1, since that is too easy. The only *gotcha* here is that the numbers in the `y` values *wrap* around using modulo. 

Flag: SC7{CLEan_L1ttleSharesJustAnotherRegret}

### Recover Me a Secret 
The goal of this challenge is given a set of points to recover the secret. Recovering the secret has some intuition early on but quickly breaks down with higher degrees of polynomials. The graph `https://www.desmos.com/calculator/0zqv3xgk7u` helps to see.

The math way uses *Lagrange Interpolation* and is required for this to work. The idea behind this algorithm is that given a set of points for a curve, you can construct a formula that will pass through all of these points. The goal is to do the following with the points: 
- Be 1 at the specified point for an `x` value.
- Be 0 at all other `x` values.

This way, when you multiply it by the value at that point, it only "turns on" at the right place and "stays off" everywhere else.

TO DO... add fancy symbols for GDoc...

```
    total = 0 
    # The summation of all the products multiplied by their y values.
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
            
            x, y = sorted_shares[individual_share_index] # Individual points from the share
            numerator *= (0 - x) # We want f(0), so we use 0 here.
            denominator *= (x0 - x)

        # Multiply the y value by the product from the previous step.
        total += y0 * (numerator * pow(denominator,-1,p))
    total = total % p
```

The algorithm is slightly difficult to get correct. Students will likely need to program this in order to do it properly. Here are a few gotchas:
- For `x` within a given formula should always be zero. This is because we want to recover the secret and remove all of the other terms.
- Use the multiplicative inverse when doing the summation of each product. In particular, when dividing the numerator by the demoninator of a given round.
- Not plugging in the proper numbers for each round.

Flag: SC7{DirtYLi11leSeCret&^*&^*&^}

### Hack Me a Secret 
The algorithm `y = secret + c1*x + ... + cn*x^n` has a key invariant that cannot be violated: `x` cannot be zero when generating points. If `x` is zero when generating the share, then the algorithm becomes `y = secret + 0 + ... + 0`. So, everything besides the `secret` becomes zero. 

When plugging in the `x` coordinate to the program, give it a `0`. The value outputted will be the secret. 

Flag: SC7{0_tru11y_1s_tHe_her0}

### Hack Me a Secret II
The algorithm `y = secret + c1*x + ... + cn*x^n` has a key invariant that cannot be violated: `x` cannot be zero when generating points. If `x` is zero when generating the share, then the algorithm becomes `y = secret + 0 + ... + 0`. So, everything besides the `secret` becomes zero. 

The *previous* challenge was plugging in a `0` but this input is now banned. However, there are multiple representations of `0` when using modulus. For instance, `0 % 101 == 0` and `101 % 101 == 0`. There is no input validation on `x` besides that it's NOT zero. So, plug in the modulus `10089886811898868001` as the `x` value. This effectively acts as `0` on the Shamir Secret Sharing algorithm as before. The `y` value is the secret. Enter this to get the flag.

Flag: SC7{Mu1tipleRepresentations0fZer0!@#$%^%$#$%^&}
