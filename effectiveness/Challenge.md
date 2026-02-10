## Efffectiveness
In Pokemon, there's a "type chart". Each *type* will do 1x, 0.5x or 2x (ignoring "not effective" types). Examples are below:

* A Normal attack on a Normal pokemon does 1x. 
* A Fire attack on a Grass pokemon does 2x. 
* A Grass attack on a Fire Pokemon does 0.5x. 

In the real game, each Pokemon can have up to 2 types where the effects *stack* or cancel each other out. For instance:

* A Pokemon with two types weak to a single attack type, is 4x. A Grass and Steel Pokemon with a Fire attack would do 4x damage. 
* A Pokemon with two types strong to a single attack type is 0.25x. A Water and Rock Pokemon against a Fire attack would do 0.25x damage. 
* A pokemon with one type weak and one type strong is neutral at 1x. A Water and Grass pokemon against a Fire attack would do 1x damage.

For this, we have built our own type chart! Can you find the single type combination that has no weaknesses? See the attached CSV file for the type chart. 

Hints: 
* You will need to program this to solve. Otherwise, there are too many possibilities and it would be easy to mess up.
* Read the math behind the calculations from above. Without an understanding of these, the problem won't be solvable.