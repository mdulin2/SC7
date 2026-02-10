from shamir import gen_values, gen_shares, print_coefficients, gen_polynomial
import random

'''
695239
Coefficients:
  Secret (constant term): 639
  Coefficient c1: 69297
  Coefficient c2: 68038
  Coefficient c3: 41218
  Coefficient c4: 16636
  Coefficient c5: 49931
  '''
def main():
    print("""Welcome to Shamir's Secret Sharing (SSS)!
This program generates shares for a secret using Shamir's Secret Sharing scheme.
Your goal is to build out shares given the information polynomial equation.
It will start with smaller numbers and work up to larger ones until you have done it. 
y = secret + c1*x^1 + c2*x^2 + ... + cn * x^n % p
-------------------------------------------------------------
Example: 2 out of 3 scheme. We need 2 shares to reconstruct the secret. 
Coefficients are: [17, 4], where the secret is 17. The modulus p is 101.
We can generate shares for x = 1, 2, 3:
- x=1: 17 + 4*1 = 21 % 101 = 21
- x=2: 17 + 4*2 = 25 % 101 = 25
- x=3: 17 + 4*3 = 29 % 101 = 29
          
So the shares are:
(1, 21), (2, 25), (3, 29)
-------------------------------------------------------------
Now, it's your turn!
          """)
    
    # First one is easy. Static numbers. 
    #gen_shares([17, 4], 3, parameters={"p": 101})  # 2 out of 3 scheme
    parameters = [
        {"p": 101, "threshold": 2, "num_shares" : 3, "coefficients": [19, 4], "reject_size" : 0}, # Basic
        {"p": 101, "threshold": 2, "num_shares" : 3, "coefficients": [45, 98], "reject_size" : 0}, # Modulus
        {"p": 991, "threshold": 3, "num_shares" : 5, "coefficients": [101, 257, 400], "reject_size" : 0}, # 3 out of 5
        {"max_point" : int(695239/3), "p": 695239, "threshold": 3, "num_shares" : 3, "reject_size" : 2},  # Larger numbers
        {"max_point" : int(695239/3), "p": 695239, "threshold": 6, "num_shares" : 10, "reject_size" : 5} # Huge amount of coefficients.
    ]

    for i in range(0, len(parameters)):
        print(f"\n--- Challenge {i} ---")
        if("coefficients" not in parameters[i] ):
            print(f"For this round, 'x' cannot be smaller than {parameters[i]['reject_size']}. If so, we will reject it.")
            # Generate 
            secret = random.randint(1, 1000)
            coeff = gen_values(secret, parameters[i]['threshold'], parameters[i].get("max_point"))
            parameters[i]['coefficients'] = coeff
    
        print(f"Generate a valid share with the following parameters:")
        print(f"Threshold: {parameters[i]['threshold']}, Num Shares: {parameters[i]['num_shares']}, Modulus p: {parameters[i]['p']}")
        print_coefficients(parameters[i]['coefficients'])

        print("Press Enter when you are ready to see the shares in format x,y...")
        share = input("Share:") 
        items = share.split(",")
        items = [int(x.strip()) for x in items]
        if len(items) != 2:
            print("Invalid input. Please enter in format x,y")
            return 

        if(items[0] < parameters[i]["reject_size"] ):
            print("You cannot use x=1 for this round. Try again.")
            return
        
        x, y = items[0], items[1]
        result_y = gen_polynomial(parameters[i]['coefficients'], x) % parameters[i]['p']
        if(result_y != y):
            print(f"Incorrect share. For x={x}, expected y={result_y}, but got y={y}. Try again.")
            return 
        else:
            print(f"Correct! Share ({x}, {y}) is valid.")
    
    print("Congratulations! You have successfully generated valid shares for all challenges.")
    
    # Print the flag from /flags/flag1.txt
    try:
        with open('/flags/flag1.txt', 'r') as f:
            flag = f.read().strip()
            print(f"Flag: {flag}")
    except Exception as e:
        print(f"Error reading flag: {e}")
main()