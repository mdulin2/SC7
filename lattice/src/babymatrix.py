import random
from time import sleep
import numpy as np

def print_flag():
    print('scc{inversion!}')

def print_header():
    prompt = '''I've realized loops are kind of lame,
so I'm sticking with normal numbers this time!

Vectors are like arrows pointing in space. They're
usually represented with a number for each axis.
[1,4,6] is an example of a 3D vector.

If you have as many vectors as dimensions, you can
make any point by adding together multiples of each
vector. 

An example:
If I have the basis a=[3,5] and b=[1,3]
I can make the point [7,6] by doing
3.75*a + -4.25*b

This is called a change of basis. A good way to
compute a change of basis is to make a matrix
where each column is a basis vector (a and b), 
and then invert the matrix. Then you can find
the new coordinates with the dot product:
M_inverse * point

'''

    for line in prompt.splitlines():
        print(line)
        sleep(0.1)
    sleep(.2)

def print_basis(basis: np.ndarray):
    print('With the basis:')
    for i in range(len(basis)):
        print(chr(ord('a') + i) + '=' + str(basis[i]))
    

def gen_prompt(dimension: int):

    if dimension > 3:
        print('extra large basis time!')
    
    vectors = []
    for i in range(dimension):
        vector = [random.randint(-99, 99) for _ in range(dimension)]
        vectors.append(vector)

    matrix = np.array(vectors).T
    while (np.linalg.det(matrix) == 0):
        vectors = []
        for i in range(dimension):
            vector = [random.randint(-99, 99) for _ in range(dimension)]
            vectors.append(vector)

        matrix = np.array(vectors).T

    print_basis(vectors)

    goal = np.random.randint(-500, 501, dimension) * 0.1

    prompt = matrix.dot(goal)

    print("find the representation of")
    print('(' + np.array2string(prompt, separator=', ', formatter={'float': '{: 0.1f}'.format})[1:-1] + ')')
    
    if dimension == 2:
        print("in terms of a and b:")
        print("(give your answer as a comma separated list like \"2, 4\")")
    elif dimension == 3:
        print('in terms of a, b, and c')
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
    
