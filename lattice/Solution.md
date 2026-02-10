## Pointing Twice

Students must compute the matrix inverse of the basis (in column form), and then take the dot product of that result and the input point.

Numpy has the ability to do this fairly easily, as does sagemath, matlab, or mathematica. Example in numpy:

```
vectors = [
    [1,2,3], # first vector
    [4,5,6], # second vector
    [7,8,9]
]
prompt = np.array([1,3,5])

conversion = np.matrix(vectors).T.I # .T is transpose, .I is inverse
answer = conversion.dot(prompt)
```

Notes:

Make sure students get the matrix in colum vector form before inverting! 


## Not quite pointing

This time, students need to round the answer to find the nearest lattice point. All this requires is something like `np.rint()` to round the answer to the nearest integer

```
...
conversion = np.matrix(vectors).T.I
answer = np.rint(conversion.dot(prompt)).astype(np.int64)
```

# Secretly pointing

The process here is more convoluted, but with a similar result. The easy and hard bases are already generated, and a message is encoded as a hard basis point with a small error. Using the good basis (just like the last two), the good lattice coordinates can be found. Then the transform is used to find the coordinates in terms of the bad basis, which reveals the message.

The actual code change is simple, adding on another change of basis to the calculated answer

```
...
converted_answer = transform_matrix.T.I.dot(answer.T).T
```

On the final round, the message _is_ the flag, as numerical ASCII. 