import pyautogui
import threading
import datetime
import time 

folder = "imgs"
time.sleep(4) 
screenSize = pyautogui.size()

def screen_shot(item):
    # Change numbers for screenshot depending on what's going on
    img = pyautogui.screenshot(region=(440, 0, 1920, 500))
    img.save("{}/{}.png".format(folder, str(item)))

# Scroll one full image over on Inspectrum
def one_scroll():
    # Move to a particular point on screen 
    pyautogui.moveTo(1500, 380)

    # # Click where we want
    pyautogui.mouseDown(button='left')

    # Far left
    #pyautogui.moveTo(400, 380, 0.3)
    pyautogui.moveTo(210, 380, 0.3)

    pyautogui.mouseUp(button='left')

for i in range(1):
    print(i) 
    screen_shot(i+10000) 
    one_scroll()

print("Ending...")
