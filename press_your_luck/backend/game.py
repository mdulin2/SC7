

# Constants that are important for gameplay 
TILE_TYPES = [
    "WHAMMY", # 0 
    "ROLL AGAIN", # 1 - goal 
    "VACATION", # 2 
    "AMOUNT", # 3
    "ITEM" # 4 
]

SCREENS = {}

# Ensure that 7 and 13 ALWAYS have a reroll :)
SCREENS[0] = [
    [1,1000],[0,None],[0,None],[2,"Hawaii"],[3,800],[0,None],[2,"Teheti"],[1,1100],[0,None], [3,200], [3,400],[2,"Chambers Bay"],[0,None],[3,900],[3,500],[0,None],[3,800],[0,None]
]

SCREENS[1] = [
    [3,200],[0,None],[2,"Japan"],[3,600],[0,None],[0,None],[2,"Istanbul"],[3,400],[0,None], [3,100], [2,"Vietnam"], [3,100],[3,800],[3,700],[0,None],[2,"Tokoyo"],[1,1100],[3,700]
]

SCREENS[2] = [
    [2,"Zimbabwe"],[0,None],[3,1000],[2,"Istanbul"],[0,None],[2,"Centralia"],[3,500], [3,700], [3,200], [2,"Aberdeen"],[0,None],[3,800],[0,None],[1,900],[3,1000],[0,None],[3,300],[3,200]
]

# The box to select on the screen - 17 of them. Ensures that the tiles aren't the same between each run :)
SELECT = [0,11,8,7,15,1,5,17,9,10,13,14,2,16,1,4,6]

if __name__ == "__main__":
    pass