import random
import base64

def clocktower(v: bytearray) -> bytearray:
    random.seed(1337)
    v = base64.b64decode(v)
    y = bytearray(len(v))
    for i in range(len(v)):
        y[i] = (v[i] ^ random.randint(0, 255)) % 256
    return y

def reverse_carrossel(v: bytearray) -> bytearray:
    random.seed(7331)
    y = bytearray(base64.b64decode(v))
    s = []
    for i in range(len(y)):
        s.append(random.randint(0, len(y)-1))
    

    for i in range(len(y)-1, -1, -1):
        z = s[i]
        x = y[i]
        y[i] = y[z]
        y[z] = x
    return y

# extracted response from the GET request to `/download_game`.
first_stage = b"mHWFscvv5wrTWfa8WMamofE6vjaCEyfPmPNGUHdKtHRlbg1Y4QuV1CbIvAZyq1lWN3SNhn6NlPHjUzd7JNVbaIjsayOoxjWv5i1snt6hRhnHjAQPNZi6r6E+AqDDB7A30Md1fRCw7tKr21vq2+KgMPkcpFmZYNYCrNb5Z3G4EIZbDuh7gla8iK0UbmSf+WwjJsBan49ucVVgSkM868zvvYB1+okUNFBz/AIiFldReblUFPxU9IiKnREFTAIs1quzb24aexKn6/xndf2wwrQzhSY8DTuf/63rz3h0nzAFSrROXzG7FUAcK/c69bxZwf4yjZKLPZGjThQtP+3rM+x4NOPJU/+MMCfLmZ4wamoXVKgILDqn+NfUeMUzWdGpC6/Xo20XEREpEDY8PAG+H75GAKqkulsUMJgMfA9WoZa8x6Ii57nHwUnspWiME020jdHdM61ll0BJ5rBFiLmRJLqntDRJ8fYw9eTuU0F9a7ihJ087o8Kqe7VfqrWeJxZ3DDoGGCIzZWTUK90Y6vTB6bjYNX6vQfGxo1qWRQNnAqnpw+bFdgNj59KSYeECkaUQ0WByE+ab4oEnJdOZrGIKmDyQ/ut9g+ikxo75cyvaEOuPEVNb2us3hF7dT4q4fj0ZDhQSq6dCdFcoAXHHj21bdtQ2yKaAietQgfkHQGIS6qQFMwAoOEQzkKAP"

dec = clocktower(first_stage)

with open("./riverfront_runner", "wb") as a:
    a.write(dec)
    
print("saved to riverfront_runner")

# extracted request from the POST request to `/rate_game`.
flag_mangled = b"XzAxZzNfX0hzX2xzYTNfQX0wRmg2a3J0MXA6M2Focm5hdWcwQ3N1cnJ3X18pcUFTSExAaF97"
    
flag = reverse_carrossel(flag_mangled)
print("FLAG:", str(flag, "utf-8"))