## Solution
This is a pattern recognition game. It is based off of the Michael Larson game show hack of Press Your Luck where he figured out the board patterns to win a bunch of money. 
  
To beat the challenge, the player must get 4000 points on the same game, which requires a *reroll* at least 4 times in a row. 
  
In this case, there are only 3 boards and 17 boxes that can be selected, which has a specific order. By knowing the box *before* the *reroll* squares, we can *predict* what the next box will be. 
  
Prior to the game starting, there is a box of numbers to help with discussing the game. These will be used to notations. There are a few squares that can have rerolls - 7 and 13 are examples of this. There are only two squares that go to 7 and 13. For 7, it's 8 and for 13 it's 10. Since we know that 8 ONLY goes to 7, it makes it a nice candidate to track but there are multiple weays to do this. 
  
Putting all of this together, if we see the highlighted portion on square 8 with a $200 box, then press the button to get a reroll on the next move. Do this 5 times in a row to get the flag. 

flag: SC6{legal_game_sh0w_hack}