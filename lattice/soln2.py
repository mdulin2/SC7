import re
import numpy as np
import os

text = input()
while not 'terms' in text:
    text +=  '\n' + input()

print(text)
bases = re.findall(r'\=\[([\d\., -]+)\]', text)
print(f"bases: {bases}")
vectors = []
for basis in bases:
    vals = basis.split(', ')
    vector = np.array(list(map(float, vals)))
    vectors.append(vector)

prompt_text = re.search(r'\(([\d\., -]+)\)', text).group(1)
prompt = np.array(list(map(float, prompt_text.split(', '))))


print(f"vectors: {vectors}")
print(f"prompt: {prompt}")

conversion = np.matrix(vectors).T.I

response = np.rint(conversion.dot(prompt)).astype(np.int64)

print(np.array2string(response, separator=',')[2:-2])
