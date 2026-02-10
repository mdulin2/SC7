from shamir import gen_values, gen_shares, print_coefficients, gen_polynomial
import random

def main():
    print("""Welcome to Shamir's Secret Sharing Challenge #3!
We are going to split the key evenly across multiple people. This will be a 10 out of 10 scheme.
This means you need all 10 shares to reconstruct the secret. Because of the high security of this, 
we decided to let people specify their own 'x' coordinates.
Can you figure out the secret?
The generation algorithm is: 
- secret + c1*x^1 + c2*x^2 + ... + cn * x^n % p
          
Hint: Remember, the secret is the constant term of the polynomial. 
""")
    
    top_value = 10089886811898868001

    # First one is easy. Static numbers. 
    #gen_shares([17, 4], 3, parameters={"p": 101})  # 2 out of 3 scheme
    parameters = {"max_point" : int(top_value / 100), "p": top_value, "threshold": 10, "num_shares" : 10} # Huge amount of coefficients.
    secret = random.randint(1, top_value // 1000)
    coeffs = gen_values(secret, parameters['threshold'], parameters['max_point'])

    print(f"Generate a valid set of shares for the following parameters:")
    print(f"Threshold: {parameters['threshold']}, Num Shares: {parameters['num_shares']}, Modulus p: {parameters['p']}")
    
    x = int(input(f"Enter your x coordinate: "))
    y = gen_polynomial(coeffs, x)
    print(f"Your share is: ({x}, {y % parameters['p']})")
    print("What's the secret? Press Enter when ready...")
    guess = int(input("Secret: "))
    if(int(guess) == secret):
        print("Correct! You have reconstructed the secret.")
        print("Congratulations! You have successfully generated valid shares for all challenges.")
        # Print the flag from /flags/flag3.txt
        try:
            with open('/flags/flag3.txt', 'r') as f:
                flag = f.read().strip()
                print(f"Flag: {flag}")
        except Exception as e:
            print(f"Error reading flag: {e}")
    else:
        print(f"Incorrect. The secret was {secret}.")
        print("Try again!")
        return
    
main()