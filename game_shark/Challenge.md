
# Overview 
- As a kid, the game shark, game genie and action replay were awesome tools for playing video games. 
- It allowed you to *modify* the game in transit. How does this actually work though?
- To use the gameshark or action replay, you'd connect the actual game to the cheating device. Then, the cheating device to the game console. This creates the perfect man in the middle position. 
- When the game console asked for a particular address, the gameshark could *change* the value being returned. For instance, if your save file had 5 lives this had to be returned from memory.
- The device could *change* the value being returned from the save file to be something *different*. This allowed for changing the amount of lives you had in the code. Besides permanent state, this could also be used on the game code itself being loaded. 
- We are going to create our own cheat codes for a pokemon knock off. Dust off your GDB skills and get to work!

## Encode
The format of the code is `address-value`. The `address` is the location in memory being written to. The `value` is the value being written to this location. Both of these are in hex but should not include the `0x` format header. An example is `11-22` is writing 0x22 to address 0x11.

Create a valid code for address `0x804ef2c` and value `1`.

## Read a Value 
There's a hidden flag within the program. Login to the machine and use GDB to view the flag within the binary in the variable `flag2`.

## Set a Value 
Now comes from the fun part... actually using the codes! The game we're playing is *pokemon*. You want to modify various fields in order to get the flags. Before the program starts, you provide a gameshark code to modify the runtime of the program. Good luck!

To interact with the challenge connect to <> over netcat (or maybe SSH). To debug the challenge, login locally to run `python3 pwn_run.py` or `gdb ./game` in order to debug the program. Using GDB is a important aspect of this solving this challenge for finding *where* in memory you need to update. 

The variable `set_me_flag_1` is the first flag of this challenge. To solve this, use the previous challenges flag to set the `set_me_flag_1` variable to be 1 instead of 0. To find the address to edit, use standard GDB commands like `p set_me_flag_1` and `p &set_me_flag_1`

Hint: 
- GDB is your friend. :) provide link to GDB cheatsheet her

## Modify Matrix
We want the most powerful pokemon imaginable! After loading the pokemon from `stats.csv`, it goes into `import_matrix` structure at 0x804d300 in memory. 

To get the flag, modify a pokemons move `power` stat to be larger than 1001 and use this attack in battle on your pokemon. If done correctly, you will get the flag. 

- Hint: 
    - There are symbols in the binary when using GDB. 
    - You can use array indexing of variables in GDB. 
    - Use the `&` to get the address of the variable instead of the value of it. 


## Modify Code 
We want a pokemon at the largest level imaginable! When a pokemon is getting experience, modify the code to provide a much larger experience value. 

Instead of modifying the *memory* of the program, modify the running code instead. This can be done using the same game shark codes as before, you just need to be clever!

Hint:
- The easiest function to modify for experience points is `never()`. To do this, ensure you're using a pokemon in this experience group, such as Charizard. 
- Conditions can be modified but it's easiest to modify the *constants* of an instruction of an `add` or `mov`. 
- x86 instructions are not aligned to 8 bytes. So, when making modifications, make sure you're not modifying more value than you antipicate. 
- Practice doing this in GDB before running this live. GDB is your friend :) Use `set {long long}0x080225ae=0x55c311f2233539b8`