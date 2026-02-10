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


def generate_chart(colors):
    amount = len(colors) * 6 # On average, 6 types are effective or ineffective
    index = 0

    effective = {}
    ineffective = {}

    while(index < amount):
        index1 = random.randint(0, len(colors)-1)
        index2 = random.randint(0, len(colors)-1)

        color1 = colors[index1]
        color2 = colors[index2]

        if(color1 in effective):
            if(color1 in ineffective and color2 in ineffective[color1]):
                continue 

            if(color2 in effective[color1]):
                continue 

            effective[color1].append(color2) 
        else:
            effective[color1] = [color2]

        if(color2 in ineffective):
            if(color2 in effective and color1 in effective[color2]):
                continue 

            if(color1 in ineffective[color2]):
                continue 
            ineffective[color2].append(color1) 
        else:
            ineffective[color2] = [color1]

        index += 1
    
    return effective, ineffective

def find_effects_per_type(colors, effective, ineffective):

    joined_color_dicts = {}
    for primary in colors: 
        for secondary in colors: 
            key = primary + "-" + secondary
            inverse_key = secondary + "-" + primary
            if(primary == secondary or inverse_key in joined_color_dicts):
                continue 

            effect_primary = effective[primary]
            ineffect_primary = ineffective[primary]

            effect_secondary = effective[secondary]
            ineffect_secondary = ineffective[secondary]
            color_dict = handle_merge(colors, effect_primary, ineffect_primary, effect_secondary, ineffect_secondary)

            key = primary + "-" + secondary
            joined_color_dicts[key] = color_dict
    
    return joined_color_dicts


def handle_merge(colors, effect_primary, ineffect_primary, effect_secondary, ineffect_secondary):

    color_dict = {}
    for color in colors: 
        amount = 0
        if color in effect_primary: amount += 1 
        if color in effect_secondary: amount += 1 
        if color in ineffect_primary: amount -= 1 
        if color in ineffect_secondary: amount -= 1 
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

def write_chart(colors, effective, ineffective):
    f = open("types.csv", "t+w")

    results = "BLANK,"
    for color in colors: 
        results += color + "," 
    results=results[:-1] + "\n"

    for primary in colors: 
        results += primary + ","

        effective_data = effective[primary]
        ineffective_data = ineffective[primary ]

        # Write every color info here
        for secondary in colors: 
            is_effective = secondary in effective_data
            is_ineffective = secondary in ineffective_data

            value = "1x"
            if(is_effective):
                value = "2x"
            elif(is_ineffective):
                value = "0.5x"
            
            results += value + ","

        # Remove extra comma and add newline
        results = results[:-1] + "\n"

    f.write(results) 
    f.close()

effective_chart, ineffective_chart = generate_chart(colors)
color_dicts = find_effects_per_type(colors, effective_chart, ineffective_chart) 
print(find_power(color_dicts)) 

write_chart(colors, effective_chart, ineffective_chart)