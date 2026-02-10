#!/usr/bin/python3
import os

if __name__ == "__main__":
    FLAG = os.environ["FLAG"]
    whitelist = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    who = input("Who you gonna call? ")
    
    for c in who:
        if c not in whitelist:
            print("Who is that??")
            exit(0)
    
    exec(who + "()")