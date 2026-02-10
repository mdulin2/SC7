## Radio Decoding
- Reverse engineer radio signals.
- Instead of making kids download Inspectrum, take screenshots of the tools output and have them use this instead. 

## Generation of Codes
### 1
```
s="SC6{things_are_OOK}"
str_real = "".join([(format(int(ord(char)),'#010b')[2:]) for char in s])
"0,1,1,1,0,0,0,1,0," + "".join([x + "," for x in str_real]) + "1,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0"
```
- https://en.wikipedia.org/wiki/Barker_code

### 2 

```
s="SC6{hmm_freqy}"
str_real = "".join([(format(int(ord(char)),'#010b')[2:]) for char in s])
"1,1,1,0,0,0,1,0" + "".join([x + "," for x in str_real]) + "1,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0"
```

### 3

```
s="SC6{4to1}"
str_real = "".join([(format(int(ord(char)),'#010b')[2:]) for char in s])
str_encoded=["1100" if x == "0" else "1011" for x in str_real]
str_encoded="".join(["1100" if x == "0" else "1011" for x in str_real])
"1,1,1,0,0,0,1,0,"  + "".join([x + "," for x in str_encoded]) + "1,1,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0"
```

## Generation of Files
- The folders fsk, ook, and ook_hard each contain a gnu radio Python file that will generate signals that are used for the challenges. Run these in gnu radio companion to create the captures. 
- Open up the capture in Inspectrum.
- Run the script `script_ui.py` which will take screenshots of each *scroll* of Inspectrum if you're on the page. This uses pyautogui under the hood. You may need to change the settings for this. 
- The images are put into `imgs`. 