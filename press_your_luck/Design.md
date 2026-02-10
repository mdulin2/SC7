## TODO 
- Have funny graphics for fails, money and successes:
    - Stretch
- Dockerize!
    - Can just use the old phone phreaking setup for this without all of the HTTPs cert things.
- Allow caching on images for better load times:
    - Edit the 'frontendServer' to remove the headers to fix this.
- Audio from show:
    - Show - https://www.youtube.com/watch?v=wHJpqFntPVc
    - Whammy 
- 'Flash' the selected one upon finishing
- Add in the 'items' like a boat and such. Would help remove some of the 800s and Whammy's that appear multiple times
    - Strech :)
- Feedback from other that would be appreciated:
    - Should we have more than ONE pattern? The original game show had 5. 
    - Should the board change faster? 
    - Should the selected item be more than 1 away?
    - How is the threshold for winning? Too high?
    - Is having the reroll in the same spot over and over again too easy?


## Explanation of how this works on the real 'Press Your Luck'
- https://priceonomics.com/the-man-who-got-no-whammies/
- https://www.alaricstephen.com/main-featured/2017/5/15/press-your-luck

## Learnings
- Flask and websocket send do NOT end the flow. 
    - Need an explicit *break* or *return* on those. 
    - I accidentally wrote a bug that would have sent back 'invalid' but wouldn't have been. 