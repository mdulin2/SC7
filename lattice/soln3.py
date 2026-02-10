import re
import numpy as np
import os

text1 = input()
while not 'hard basis' in text1:
    text1 +=  '\n' + input()
text2 = input()
while not 'transform' in text2:
    text2 += '\n' + input()
text3 = input()
while not 'terms' in text3:
    text3 += '\n' + input()

print(text1)
bases = re.findall(r'\=\[([\d\., -]+)\]', text1)
print(f"bases: {bases}")
vectors = []
for basis in bases:
    vals = basis.split(', ')
    vector = np.array(list(map(float, vals)))
    vectors.append(vector)
basis_matrix = np.matrix(vectors)

hard_bases =  re.findall(r'\=\[([\d\., -]+)\]', text2)
hard_vectors = []
for basis in hard_bases:
    vals = basis.split(', ')
    vector = np.array(list(map(float, vals)))
    hard_vectors.append(vector)
hard_matrix = np.matrix(hard_vectors)

transform =  re.findall(r'\[([\d\., -]+)\]', text3)
transform_vectors = []
for basis in transform:
    vals = basis.split(', ')
    vector = np.array(list(map(float, vals)))
    transform_vectors.append(vector)
transform_matrix = np.matrix(transform_vectors, dtype=np.float64)

prompt_text = re.search(r'\(([\d\., -]+)\)', text3).group(1)
prompt = np.array(list(map(float, prompt_text.split(', '))))

# Inverse of nice basis
conversion = basis_matrix.I.T

# Dot product to get coordinates in nice basis from the cloest points
print("First: ", conversion, prompt.T)
response = np.rint(conversion.dot(prompt.T)).astype(np.int64).T

print("Second:", transform_matrix.T.I, response)
converted_result = transform_matrix.T.I.dot(response).T

print(np.array2string(converted_result, separator=',')[2:-2])
