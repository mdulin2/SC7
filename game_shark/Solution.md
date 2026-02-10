
## Encode 
- 804ef2c-1

## Read a Value 
- The `game.c` file has a flag in it in the variable `flag2`. However, it's not in the source code. To get people used to GDB, students should use it to solve this challenge. 
- So, login to the machine for debugging purposes. Open the program in gdb with `gdb ./game`. Within the file, use `p flag2` and this will output the flag. 
- Flag: SC7{you_read_me_out_you_set_me_free}

## Set First Value 
- p &set_me_flag_1; 
- Create the code.
- 804ef4c-1
- Win the game.
- Flag: SC7{one_step_1_stEp}

## Modify Stats
- The stats are stored within `import_matrix`. We want to modify this. The matrix is organized from rows to columns. So, the first index is the *column* or individual stat, such as the pokemon name. The second index is the specific entry or row. 
- We're going to choose a *move* and a *pokemon* for this. Since Dragonite (1) is at the beginning and *mist* is the first move, we're going to use this. However, any move and pokemon would work.
- Get address of move matrix: `p &import_matrix`
- The power points of the first move are stored in index 6, as shown in the CSV file and in the comments. Dragonite is in the 0th index. So, to get the address of this, we use `p &import_matrix[6][0]` = `0x804dc80`. 
- The value stored there is the *string* zero. To add our own value, we need to also specify a string that is a large number. Something like `11111` is sufficient.
- Create the code. Translate the address and value to hex for the code: `804dc80-3131313131`
- Use the move `mist`, which is the one with the large attack, to trigger the flag condition. Win the game as normal. 
- Flag: SC7{chArmand3r_ember}

## Modify code
- There are multiple ways to go about changing the running code. In particular, the instructions will need to be changed. The easiest way, as hinted at in the hints, is modifying the function `never()` to return more than 1337. This is because the code only returns a hardcoded value and doesn't do any fancy calculations.
- To do this, use a pokemon with the 'never' experience type. Charzard is the only example of this level up group. The function is only a few lines of assembly: at the end of it is the `1337` being added to the stack in the instruction `mov eax,0x539`. We want to modify this line at `0x0804a5ce`. To see the diassembly, run the command `disas never` in GDB.
- If you try to modify only this line, it'll fail though. The game shark code is writing 8 bytes. So, we need to make sure that we modify this magic value to be very large and then keep all of the other code the same. At this address is `0x55c35d00000539b8`, where `0x539` is the magic value. Change this to be larger with 0x55c35d11111539b8
- Code - 0804a5ce-55c35d11111539b8
- set {long long}0x0804a5ce=0x55c35d11111539b8
- Flag: SC7{cHarzard_1eve1_up_1M}