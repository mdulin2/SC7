## Game Shark Series
- As a kid, the game shark, game genie and action replay were awesome tools for playing video games. 
- It allowed you to *modify* the game in transit. How does this actually work though?
- To use the gameshark or action replay, you'd connect the actual game to the cheating device. Then, the cheating device to the game console. This creates the perfect man in the middle position. 
- When the game console asked for a particular address, the gameshark could *change* the value being returned. For instance, if your save file had 5 lives this had to be returned from memory.
- The device could *change* the value being returned from the save file to be something *different*. This allowed for changing the amount of lives you had in the code. Besides permanent state, this could also be used on the game code itself being loaded. 
- I want to recreate this but with its own code system where students need to figure out how to write the codes to perform the particular actions in the game. 

## Challenge Ideas
- Decode a given code
- Encode with a series of options
- Use the second challenges solution on the challenge to get familiar with it...
- Create a code to edit in value memory 
- Create a code to edit the game code to do something unexpected

## Design 
- Learn the action replay/gameshark scheme for creating codes. Do this or something simplier.
    - Game genie had a weird encoding scheme with mappings from character to character:
        - https://gamehacking.org/library/114
        - https://games.technoplaza.net/ggencoder/js/
    - Action replays appear to be encrypted as well:
        - Much more functionality. Allows for conditionals
        - DS - https://nintendq.forumotion.com/t45-action-replay-code-types
    - Simple format by me:
        - 32bit address, 32bit value
        - Seperated by hash 
        - Hex encoded
        - `100000000-000000000` would write 0 to address 0x100000000
        - Is this too simple? Could base64 encode it or something... hmmm. TODO
- A simple C file for loading a video game:
    - User profile being loaded
    - Button clicking game
    - Badges and presses
- How to implement:
    - Use the pwndbg GDB library for interacting with this. 
        1. Add breakpoints then custom hooks based upon user provided input using GDB script. 
        2. Write the Python script to interact with the binary for you, depending on the operations you're trying to perform.
        3. Wrapper Python script (remote access only of course) to interact with the program from a Python CLI. If it's a C thing, we handle it one way. If it's a GDB thing, we do it ourselves. 
        4. Start using pwntools the attach and detach using GDB whenever I need to do something to the program
            - https://stackoverflow.com/questions/9746018/gdb-attach-to-a-process-without-stop
    - Implement an arbitrary write based upon the code that is parsed in C.
    - Start binary, then attach using GDBScript to make change at specific points in the code.
