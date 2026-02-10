from pwn import * 
import subprocess
import string

context.log_level = 'error'

binary = "/home/game/game" 

elf = ELF(binary)


print("====================")
print("Starting Game Shark")
print("====================")
p = process([elf.path.encode("utf-8")], aslr=False)
pid = p.__getattr__("pid")


def get_game_shark_codes():
    index = 0
    go = input("y/n: Input game shark code: ")
    changes = []
    while((go == "y" or go == "Y") and index <= 5):

        code = input("Input game code:")
        
        # Sanity check on code and parse it for the proper data
        address, value = parse_code(code) 
        if(address == False):
            continue
        
        print("Saving code for address {} and value {}".format(hex(address), hex(value))) 

        go = input("y/n: Input game shark code: ")
        changes.append([address, value])
        index += 1

    return changes

def parse_code(data):
    parsed_data = data.split("-")
    if(len(parsed_data) != 2):
        print("Invalid format - not seperated properly")
        return False, False 

    # Hexadecimal characters check
    if(not (all(c in string.hexdigits for c in data[0]) or all(c in string.hexdigits for c in data[1]))):
        print("Invalid format - not all hex chars")
        return False, False

    try:
        address = int(parsed_data[0],16) 
        value = int(parsed_data[1],16)
    except Exception as E:
        print(E)
        return False, False
    
    return address, value

def choose_pokemon():
    prompt = p.recvuntil(b">").decode("utf-8")
    print(prompt, end="")

    pokemon_no = input("")
    p.sendline(pokemon_no.encode("utf-8")) 

    level_prompt = p.recvuntil(b">").decode("utf-8")
    print(level_prompt ,end="")
    level_no = input("")
    p.sendline(level_no.encode("utf-8")) 
    return 


def battle():
    match_going = True
    while(match_going == True):
        prompt = p.recv(10000, timeout=3)

        # If we ended and there's no more battle...
        if(b">" not in prompt):
            print("Ending... error or battle over. Please try again...")
            print(prompt.decode("utf-8"),end="\n")
            #print(p.recvall(timeout=2).decode("utf-8"))
            match_going = False
            continue
        
        print(prompt.decode("utf-8"),end="")
        move_no = input("")
        p.sendline(move_no.encode("utf-8")) 

# Wait until all matrix entries have been loaded in
def wait_init():
    p.recvuntil(b"Done loading pokemon...")

# Run each of the commands in GDB
def load_changes(changes):
    wait_init() 

    print("Running codes...")
    for entry in changes:
        address = entry[0]
        value = entry[1]

        # Attempt to execute the code in GDB
        # If successful, store the command to be ran LATER as well... to emulate the 'action replay' feel 
        result = subprocess.run(["gdb", binary, "-p", str(pid) , "--silent", "-ex", "set {{long long}}{} = {}".format(hex(address), hex(value)), "-ex", "quit"], capture_output = True, text=True)

        if("Cannot access memory at address" in result.stdout or "Cannot access memory at address" in result.stderr):
            print("Unable to perform write to address {} with value of {}".format(hex(address), hex(value)))
        else:
            print("Successful write to address {} with value of {}".format(hex(address), hex(value)))

        # TODO - handle the processing above
        # If successful, point this out. If failed, point this out. 
        
    print("Finished running codes...") 

codes = get_game_shark_codes()
load_changes(codes) 

# Get YOUR pokemon
choose_pokemon()

# Choose the opponents pokemon
choose_pokemon()

# Play the game
battle()
