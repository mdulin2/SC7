import random 

# List of colors
colors = [
    "Blue", 
    "Red", 
    "Green", 
    "Yellow", 
    "Purple", 
    "Pink", 
    "Gold", 
    "Silver", 
    "Bronze", 
    "Magenta", 
    "Rainbow", 
    "Neopolitan",
    "Navy",
    "White", 
    "Black"
]


def read_chart(filename):
    f = open(filename, "r")

    data = f.readlines()
    colors = data[0].split(",")[1:-1]
    data = data[1:]

    all_color_dict = {}
    for line in data:
        entries = line.split(",")
        current_color = entries[0]
        entries = entries[1:]

        color_lookup = {}
        index = 0
        for entry in entries:
            if(entry == "1x"):
                value = 0
            elif(entry == "0.5x"):
                value = -1 
            elif(entry == "2x"):
                value = 1
            else:
                continue
            
            color_lookup[colors[index]] = value
            index +=1

        all_color_dict[current_color] = color_lookup

    return colors, all_color_dict

def generate_joint_typing(colors, color_dict):
    joined_color_dicts = {}
    for primary in colors: 
        for secondary in colors: 
            key = primary + "-" + secondary
            inverse_key = secondary + "-" + primary

            # Check for duplicate keys
            #if(inverse_key in joined_color_dicts):
            # continue 
        
            primary_data = color_dict[primary]
            secondary_data = color_dict[secondary]

            join_dict = handle_merge(colors, primary_data, secondary_data)
            joined_color_dicts[key] = join_dict 
    
    return joined_color_dicts

def handle_merge(colors, primary, secondary):
    color_dict = {}
    for color in colors: 
        amount = 0
        amount += primary[color]
        amount += secondary[color ]
        color_dict[color] = amount 
    
    return color_dict           

def find_power(color_dicts):
    counter = 0
    for color_item in color_dicts:
        found = True 
        color_map = color_dicts[color_item]
        for color in color_map:
            value = color_map[color ]
            if(value < 0):
                found = False
                break 

        if(found == True):
            print(color_item, color_map) 
            counter += 1
            #return True 

    return counter == 1

colors, all_color_dict = read_chart("types.csv")
joined_colors = generate_joint_typing(colors, all_color_dict)
print(find_power(joined_colors))
