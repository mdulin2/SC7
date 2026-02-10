from collections import defaultdict
from math import gcd
from functools import reduce

'''
Key is infinitely expanded
'''
def vigenere_encrypt(plaintext, key):
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    ciphertext = ''
    key_length = len(key)

    ## Map each character of the key to its corresponding integer value
    key_int = [alphabet.index(i.upper()) for i in key if i.upper() in alphabet]
    index_for_write = 0 
    for i, char in enumerate(plaintext):
        c = char.upper()
        if c in alphabet:
            pi = alphabet.index(c)

            ## Infinite length key. Use the index_for_write
            ki = key_int[index_for_write % key_length]

            ## Rotate the data to encrypt it.
            ci = (pi + ki) % len(alphabet)
            ciphertext += alphabet[ci]
            index_for_write += 1
        elif char == "-":
            ciphertext += "-"
    return ciphertext

def vigenere_decrypt(ciphertext, key):
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    plaintext = ''
    key_length = len(key)
    key_int = [alphabet.index(i.upper()) for i in key if i.upper() in alphabet]
    index_for_write = 0
    for i, char in enumerate(ciphertext):
        c = char.upper()
        if c in alphabet:
            ci = alphabet.index(c)
            ki = key_int[index_for_write % key_length]
            pi = (ci - ki + len(alphabet)) % len(alphabet)
            plaintext += alphabet[pi]
            index_for_write += 1
        else:
            plaintext += char
    return plaintext

plaintext = "the quick brown fox jumped over the lazy dog"
key = "lion"
ciphertext = vigenere_encrypt(plaintext, key)

print(ciphertext)

# Found by staring at the output of the previous section.
result = vigenere_decrypt(ciphertext, key)

# Flag is at the very end of it.
print(result)