import random
from time import sleep
import numpy as np


def print_flag():
    print('scc{just_round_it_off}')

def print_header():
    prompt1 = '''In the last challenge, we could make any point we wanted by
scaling and adding vectors together. This time, we're going
to make a lattice.

A lattice is also made with basis vectors, but they can
only be scaled by integers. This means that a lattice
looks like a repeating set of points instead of filling up
an entire space.

If we start with the basis vectors a=[2,0] and b=[0,1],
this means that the following points are in the lattice:

^ +y
|
* (0,2)       * (2,2)
|
* (0,1)       * (2,1)
| (0,0)         (2,0)
*------+------*------+--> +x 

But (1,1) is not in the lattice, because to make that you
need 0.5*a + b, which is not an integer.

'''
    prompt2 = '''If you have a "nice" basis, where the vectors in the basis
are all short and at right angles to each other, it's not
too hard to find which lattice point is closest to a given
point. Do the change of basis algorithm just like before
and then round up or down to the nearest integer.

An example:
With the basis from before, [2,0] and [0,1], find the
nearest lattice point to (1.8, 1.7).

The basis is:
[2, 0]
[0, 1]

Inverted, that's 
[.5, 0]
[0,  1]

Multiplying by the point and rounding gives
M^-1 * [1.8, 1.7] = [0.9, 1.7] -> lattice point [1,2]

If we draw this out, it looks correct. The new point is
closest to the top right point.

^ +y
|
* (0,2)       * (2,2)
|           * <------- (1.8, 1.7)
* (0,1)       * (2,1)
| (0,0)         (2,0)
*------+------*------+--> +x 

'''

    for line in prompt1.splitlines():
        print(line)
        sleep(0.1)
    
    input('... press enter to continue')

    for line in prompt2.splitlines():
        print(line)
        sleep(0.1)
    
    sleep(.4)

def projection_scale(u, v):
    return np.dot(u, v) / np.dot(u, u)

def proj(u, v):
    return np.dot(projection_scale(u, v), u)

def gram_schmidt(orthobasis, basis): 
    orthobasis[0] = basis[0]
    for i in range(1, basis.shape[1]):  # Loop through dimension of basis.
        orthobasis[i] = basis[i]
        for j in range(0, i):
            orthobasis[i] -= proj(orthobasis[j], basis[i])
    return orthobasis

def reduction(orthobasis, basis, k):
    total_reduction = 0
    for j in range(k-1, -1, -1):
        m = round(projection_scale(orthobasis[j], basis[k]))
        total_reduction += np.dot(m, basis[j])[0]
        basis[k] -= np.dot(m, basis[j])
    if total_reduction > 0:
        gram_schmidt(orthobasis, basis)




def lll(input_basis: np.matrix) -> np.matrix:
    basis = input_basis.copy()
    orthobasis = basis.copy()

    k = 1

    gram_schmidt(orthobasis, basis)
    while k <= basis.shape[1] - 1:
        reduction(orthobasis, basis, k)

        c = .75 - projection_scale(orthobasis[k-1], basis[k])**2
        if np.linalg.norm(orthobasis[k])**2 >= np.dot(c, np.linalg.norm(orthobasis[k-1]**2)):
            k += 1
        else: 
            basis[[k, k-1]] = basis[[k-1, k]]
            gram_schmidt(orthobasis, basis)
            k = max([k-1, 1])       

    return orthobasis.copy() 



def gen_basis(dimension: int):
    vectors = []
    for i in range(dimension):
        vector = np.random.randint(-90, 90, dimension)
        vectors.append(vector.astype(np.float64))

    matrix = np.array(vectors)
    
    while (abs(np.linalg.det(matrix)) < 0.00001):
        vectors = []
        for i in range(dimension):
            vector = np.random.randint(-90, 90, dimension)
            vectors.append(vector.astype(np.float64))

        matrix = np.array(vectors)
    
    matrix = lll(matrix).astype(np.int64)
    return matrix

def print_basis(basis: np.ndarray):
    print('With the basis:')
    for i in range(len(basis)):
        print(chr(ord('a') + i) + '=' + np.array2string(basis[i], separator=', ', formatter={'float': '{:.1f}'.format}))

def test_prompt(basis, prompt, expected):
    matrix = np.matrix(basis).T.I

    result = np.rint(matrix.dot(prompt.T)).astype(np.int64)

    return (result == expected).all()


def gen_prompt(dimension: int):
    if dimension > 3:
        print('extra large basis time!')
    
    basis = gen_basis(dimension)
    goal = np.random.randint(-30, 30, dimension)
    coords = basis.T.dot(goal)
    delta = (np.random.rand(dimension) - 0.5 ) * 0.7
    prompt = coords + delta

    while not test_prompt(basis, prompt, goal):
        goal = np.random.randint(-30, 30, dimension)
        coords = basis.T.dot(goal)
        delta = (np.random.rand(dimension) - 0.5 ) * 0.7
        prompt = coords + delta

    print_basis(basis)

    print(f"find the closest lattice point to")
    print('(' + np.array2string(prompt, separator=', ', formatter={'float': '{: 0.1f}'.format})[1:-1] + ')')
    
    if dimension == 2:
        print("in terms of a and b:")
        print("(give your answer as a comma separated list like \"2, 4\")")
    else:
        print('in terms of each of the basis vectors')

        
    response = input('>').split(',')
    answer = np.array(list(map(float, response)))

    diff = goal - answer

    if all(x < 0.01 for x in diff):
        print('correct!\n')
        sleep(.1)
        return True
    else:
        print('incorrect\n')
        return False

def main():
    print_header()
    try:
        if gen_prompt(2):
            if gen_prompt(3):
                if gen_prompt(8):
                    print_flag()
    except:
        print('something went wrong')

if __name__ == '__main__':
    main()