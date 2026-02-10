import random
from time import sleep
import numpy as np
from difflib import SequenceMatcher

np.set_printoptions(linewidth=120)

def print_flag():
    print('now convert the last recovered message from decimal to ASCII!')

def print_header():
    prompt1 = '''I mentioned that it's easy to find lattice points when you
have a nice basis. But if the basis is bad, and has a lot
of vectors that are very close to each other or very long,
it becomes practically impossible. This is one of the
ideas that lattice cryptography uses.

If you start with a nice basis, you can add the vectors
to each other to make a very difficult basis. You can
still find the nearest point, by converting back to the
nice basis, but anyone who only knows the bad basis
cannot. This sounds a lot like public key crypto!

Here's the whole scheme:
1. Make a nice basis
2. Find a transformation to turn it into a bad basis
3. Publish the bad basis
4. Someone else wants to encrypt something, so they
   take their secret message and multiply the bad basis
   by it. To hide what they did, they add a small error
5. You can use the good basis to figure out the closest
   lattice point, which revelas the secrete message.

'''

    for line in prompt1.splitlines():
        print(line)
        sleep(0.1)
    
    sleep(.3)

def projection_scale(u, v):
    return np.dot(u, v) / np.dot(u, u)

def proj(u, v):
    return np.dot(projection_scale(u, v), u)

def gram_schmidt(orthobasis, basis): 
    orthobasis[0] = basis[0]
    for i in range(1, basis.shape[1]):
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

def test_prompt(basis, prompt, expected, transform):
    matrix = np.matrix(basis).I.T

    result = np.rint(matrix.dot(prompt.T)).astype(np.int64)

    converted_result = transform.T.I.dot(result)

    return (abs(converted_result.T - expected) < 0.0001).all()

def test_cheat(basis, prompt):
    conversion = basis.I.T
    response = np.rint(conversion.dot(prompt.T)).astype(np.int64)
    decoded = ''.join(list(map(chr, np.asarray(response).flatten())))
    if SequenceMatcher(None, decoded, 'SC7{lwe}').ratio() > .74: # oh my god this is awful don't do this
        return False #                 in retrospect don't do this entire project, the whole thing is awful
    return True

def gen_setup(dimension: int):
    basis = gen_basis(dimension)

    hard_transform = np.random.randint(60, 64, (dimension, dimension))
    while np.linalg.det(hard_transform) < 0.0001:
        hard_transform = np.random.randint(60, 64, (dimension, dimension))
    hard_transform = np.matrix(hard_transform)
    hard_basis = hard_transform.dot(basis)

    message = np.random.randint(1, 10, dimension)
    if dimension == 8:
        message = np.array(list(map(ord, 'SC7{lwe}')))
    base_coords = hard_basis.T.dot(message)
    delta = (np.random.rand(dimension)) * 30 + 10
    prompt = base_coords + delta

    count = 0
    while not test_prompt(basis, prompt, message, hard_transform) or not test_cheat(hard_basis, prompt):
        if count > 500:
            return gen_setup(dimension)
        # print('again')
        message = np.random.randint(1, 10, dimension)
        if dimension == 8:
            message = np.array(list(map(ord, 'SC7{lwe}')))
        base_coords = hard_basis.T.dot(message)
        delta = (np.random.rand(dimension) ) * 30 + 10
        prompt = base_coords + delta
        count += 1
    
    return basis, hard_basis, hard_transform, message, prompt

def gen_prompt(dimension: int):
    if dimension > 3:
        print('extra large basis time!')
    
    basis, hard_basis, hard_transform, message, prompt = gen_setup(dimension)

    print_basis(basis)

    print('\nand the hard basis:')
    for i in range(len(hard_basis)):
        print('hard_' + chr(ord('a') + i) + '=' + np.array2string(hard_basis[i], separator=', ', formatter={'float': '{:.1f}'.format})[1:-1])

    print('\nmade by multipliying the following transform with the original basis:')
    for i in range(len(hard_transform)):
        print(np.array2string(hard_transform[i], separator=', ', formatter={'float': '{:.1f}'.format})[1:-1])



    print(f"\nfind the closest lattice point to")
    print('(' + np.array2string(prompt, separator=', ', formatter={'float': '{: 0.1f}'.format})[2:-2] + ')')
    
    if dimension == 2:
        print("in terms of hard_a and hard_b:")
        print("(give your answer as a comma separated list like \"2, 4\")")
    else:
        print('in terms of each of the hard basis vectors')

    response = input('>').split(',')
    answer = np.array(list(map(float, response)))

    diff = message - answer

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