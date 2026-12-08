import os
import numpy as np
import re
import time
import math

start = time.time()

Day = 7
test= False   
DEBUG = True
DEBUG_log = ''
root = os.path.join(os.getcwd(), f"Day{Day:02d}")

input_dir = ""
if test:
    input_dir = os.path.join(root, 'test_input.txt')
else:
    input_dir = os.path.join(root, 'input.txt')

try:
    with open(input_dir, 'r') as file_in:
        input = file_in.read()
except IOError as e:
    print(f"Error while reading file\n{e}")
    
def task1(input):
    global DEBUG_log
    #This time we start at shovel and locate everything recursively in a FIFO system.
    
    instructions = []
    locations = []

    # Set up regexes:
    r_is_at = r'(?P<Location>\S*) is at (?P<Coords>\d*,\d*)'
    r_is_between = r'(?P<Location>\S*) is between (?P<Between1>\S*) and (?P<Between2>\S*)'
    r_is_compared = r'(?P<Location>\S*) is (?P<CompCoords>[+-]\d*,[+-]\d*) from (?P<CompLoc>\S*)'

    
    #Locations with known coordinates:
    matches = re.finditer(r_is_at, input)
    for match in matches:
        location = match.group('Location')
        coords = match.group('Coords').split(',')
        instructions.append({
            'Location' : location,
            'Type' : 0,
            'args': {
                'Coord_1' : int(coords[0]),
                'Coord_2' : int(coords[1])}
        })

    matches = re.finditer(r_is_between, input)
    for match in matches:
        location = match.group('Location')
        between_1 = match.group('Between1')
        between_2 = match.group('Between2')

        instructions.append({
            'Location' : location,
            'Type' : 1,
            'args': {
                'Between1' : between_1,
                'Between2' : between_2}
        })

    matches = re.finditer(r_is_compared, input)
    for match in matches:
        location = match.group('Location')
        comp_coords = match.group('CompCoords').split(',')
        comp_loc = match.group('CompLoc')

        instructions.append({
            'Location' : location,
            'Type' : 2,
            'args': {
                'Comp_Loc' : comp_loc,
                'Comp_Coord_1' : comp_coords[0],
                'Comp_Coord_2' : comp_coords[1]}
        })
    

    def find_location(location_name):
        # check if location is already found:
        location = next((loc for loc in locations if loc['Location'] == location_name), None)
        if location is None:
            instruction = next((inst for inst in instructions if inst['Location'] == location_name), None)
            if instruction == None:
                raise Exception(f"We are looking for a location ({location_name}) that has no instructions")
            arguments = instruction['args']
            if instruction['Type'] == 0:
                # We know where it at
                Coord_1 = arguments['Coord_1']
                Coord_2 = arguments['Coord_2']
            elif instruction['Type'] == 1:
                # We know where it between
                between_1 = find_location(arguments['Between1'])
                between_2 = find_location(arguments['Between2'])

                Coord_1 = int((between_1['Coord_1']+between_2['Coord_1'])/2)
                Coord_2 = int((between_1['Coord_2']+between_2['Coord_2'])/2)
            elif instruction['Type'] == 2:
                # We know it's relative location
                # Step 1, find relative location
                rel_loc = find_location(arguments['Comp_Loc'])
                
                # Step 2, parse relative coordinates
                rel_coord_1 = arguments['Comp_Coord_1']
                rel_coord_2 = arguments['Comp_Coord_2']
                if rel_coord_1[0] == '+':
                    rel_coord_1 = int(rel_coord_1[1:])
                elif rel_coord_1[0] == '-':
                    rel_coord_1 = int(rel_coord_1[1:]) * -1
                else:
                    raise Exception('Something went wrong when parsing relative coordinates')

                if rel_coord_2[0] == '+':
                    rel_coord_2 = int(rel_coord_2[1:])
                elif rel_coord_2[0] == '-':
                    rel_coord_2 = int(rel_coord_2[1:]) * -1
                else:
                    raise Exception('Something went wrong when parsing relative coordinates')

                Coord_1 = rel_loc['Coord_1'] + rel_coord_1
                Coord_2 = rel_loc['Coord_2'] + rel_coord_2

            else:
                raise Exception("Invalid Instruction")

            location = {
                'Location' : location_name,
                'Coord_1' : Coord_1,
                'Coord_2' : Coord_2
            }
            locations.append(location)

            return location
        else:
            return location

    # Find shovel
    shovel_loc = find_location("SHOVEL")

    if DEBUG:
        for location in locations:
            DEBUG_log += f'Location "{location['Location']} is at Coordinates {location['Coord_1']},{location['Coord_2']}\n' 
    

    return(f"The Shovel was found at location {shovel_loc['Coord_1']},{shovel_loc['Coord_2']}")

def task2_attempt_whatever(input):
    global DEBUG_log
    
    instructions = []
    locations = []
    # Set up regexes:
    r_is_at = r'(?P<Location>\S*) is at (?P<Coords>\d*,\d*)'
    r_is_between = r'(?P<Location>\S*) is between (?P<Between1>\S*) and (?P<Between2>\S*)'
    r_is_compared = r'(?P<Location>\S*) is (?P<CompCoords>[+-]\d*,[+-]\d*) from (?P<CompLoc>\S*)'
    
    #Locations with known coordinates:
    matches = re.finditer(r_is_at, input)
    for match in matches:
        location = match.group('Location')
        coords = match.group('Coords').split(',')
        instructions.append({
            'Location' : location,
            'Type' : 0,
            'Coord_1' : int(coords[0]),
            'Coord_2' : int(coords[1])
            })

    matches = re.finditer(r_is_between, input)
    for match in matches:
        location = match.group('Location')
        between_1 = match.group('Between1')
        between_2 = match.group('Between2')

        instructions.append({
            'Location' : location,
            'Type' : 1,
            'Between1' : between_1,
            'Between2' : between_2
            })

        #on the other side:
        instructions.append({
            'Location' : between_2,
            'Type' : 3,
            'Across' : between_1,
            'Center' : location
            })

        instructions.append({
            'Location' : between_1,
            'Type': 3,
            'Across': between_2,
            'Center' : location
        })

    matches = re.finditer(r_is_compared, input)
    for match in matches:
        location = match.group('Location')
        comp_coords = match.group('CompCoords').split(',')
        comp_coords_01 = comp_coords[0]
        comp_coords_02 = comp_coords[1]
        comp_loc = match.group('CompLoc')

        if comp_coords_01[0] == '+':
            comp_coords_01 = int(comp_coords_01[1:])
        elif comp_coords_01[0] == '-':
            comp_coords_01 = int(comp_coords_01[1:]) * -1
        else:
            raise Exception('Something went wrong when parsing relative coordinates')
        
        if comp_coords_02[0] == '+':
            comp_coords_02 = int(comp_coords_02[1:])
        elif comp_coords_02[0] == '-':
            comp_coords_02 = int(comp_coords_02[1:]) * -1
        else:
            raise Exception('Something went wrong when parsing relative coordinates')

        
        instructions.append({
            'Location' : location,
            'Type' : 2,
            'Comp_Loc' : comp_loc,
            'Comp_Coord_1' : comp_coords_01,
            'Comp_Coord_2' : comp_coords_02})

        # Reverse connection:
        instructions.append({
            'Location' : comp_loc,
            'Type' : 2,
            'Comp_Loc' : location,
            'Comp_Coord_1' : comp_coords_01*-1,
            'Comp_Coord_2' : comp_coords_02*-1})

    #Check all instructions until we find no new locations
    new_locations = True
    while new_locations:
        new_locations = False
        instructions_to_remove=[]
        for instruction in instructions:
            location_name = instruction['Location']
            location = next((loc for loc in locations if loc['Location'] == location_name), None)
            if location != None:
                # We already know this location
                instructions_to_remove.append(instruction)
                new_locations = True
            else:
                instruction_type = instruction['Type']
                if instruction_type == 0:
                    # instruction tells us where we are
                    Coord_1 = instruction['Coord_1']
                    Coord_2 = instruction['Coord_2']
                    location = {
                        'Location' : location_name,
                        'Coord_1' : Coord_1,
                        'Coord_2' : Coord_2
                    }
                    new_locations = True
                    locations.append(location)
                    instructions_to_remove.append(instruction)

                elif instruction_type == 1:
                    # We know where it between
                    between_1 = next((loc for loc in locations if loc['Location'] == instruction['Between1']), None)
                    between_2 = next((loc for loc in locations if loc['Location'] == instruction['Between2']), None)
                    
                    if between_1 != None and between_2 != None:
                        # We can use this instruction
                        Coord_1 = int((between_1['Coord_1']+between_2['Coord_1'])/2)
                        Coord_2 = int((between_1['Coord_2']+between_2['Coord_2'])/2)
                        location = {
                            'Location' : location_name,
                            'Coord_1' : Coord_1,
                            'Coord_2' : Coord_2
                        }
                        new_locations = True
                        locations.append(location)
                        instructions_to_remove.append(instruction)

                elif instruction_type == 2:
                    # We know it's relative position
                    rel_loc = next((loc for loc in locations if loc['Location'] == instruction['Comp_Loc']), None)

                    if rel_loc != None:
                        Coord_1 = rel_loc['Coord_1'] + instruction['Comp_Coord_1']
                        Coord_2 = rel_loc['Coord_2'] + instruction['Comp_Coord_2']
    
                        location = {
                            'Location' : location_name,
                            'Coord_1' : Coord_1,
                            'Coord_2' : Coord_2
                        }
                        new_locations = True
                        locations.append(location)
                        instructions_to_remove.append(instruction)
                
                elif instruction['Type'] == 3:
                    # We know a location in the center and one across form it
                    Center = next((loc for loc in locations if loc['Location'] == instruction['Center']), None)
                    Across = next((loc for loc in locations if loc['Location'] == instruction['Across']), None)
                    
                    if Center != None and Across != None:
                        #Loop prevention
                        Coord_1 = Across['Coord_1']-Center['Coord_1']
                        Coord_2 = Across['Coord_2']-Center['Coord_2']
                        location = {
                            'Location' : location_name,
                            'Coord_1' : Coord_1,
                            'Coord_2' : Coord_2
                        }
                        new_locations = True
                        locations.append(location)
                        instructions_to_remove.append(instruction)
                else:
                    raise Exception("Invalid Instruction")

        # Remove instructions
        for instruction in instructions_to_remove:
            instructions.remove(instruction)
        #Continue until we can determine no new locations

        if new_locations == False:
            #Stop for debugging
            pass

    if DEBUG:
        # Get list of all Locations:
        for location in locations:
            DEBUG_log += f'Location {location['Location']} is at {location['Coord_1']},{location['Coord_2']}\n'


    return None


def task2(input):
    global DEBUG_log
    
    instructions = []
    locations = []
    checked = []
    # Set up regexes:
    r_is_at = r'(?P<Location>\S*) is at (?P<Coords>\d*,\d*)'
    r_is_between = r'(?P<Location>\S*) is between (?P<Between1>\S*) and (?P<Between2>\S*)'
    r_is_compared = r'(?P<Location>\S*) is (?P<CompCoords>[+-]\d*,[+-]\d*) from (?P<CompLoc>\S*)'
    
    #Locations with known coordinates:
    matches = re.finditer(r_is_at, input)
    for match in matches:
        location = match.group('Location')
        coords = match.group('Coords').split(',')
        instructions.append({
            'Location' : location,
            'Type' : 0,
            'Coord_1' : int(coords[0]),
            'Coord_2' : int(coords[1])
            })

    matches = re.finditer(r_is_between, input)
    for match in matches:
        location = match.group('Location')
        between_1 = match.group('Between1')
        between_2 = match.group('Between2')

        instructions.append({
            'Location' : location,
            'Type' : 1,
            'Between1' : between_1,
            'Between2' : between_2
            })

        #on the other side:
        instructions.append({
            'Location' : between_2,
            'Type' : 3,
            'Across' : between_1,
            'Center' : location
            })

        instructions.append({
            'Location' : between_1,
            'Type': 3,
            'Across': between_2,
            'Center' : location
        })

    matches = re.finditer(r_is_compared, input)
    for match in matches:
        location = match.group('Location')
        comp_coords = match.group('CompCoords').split(',')
        comp_coords_01 = comp_coords[0]
        comp_coords_02 = comp_coords[1]
        comp_loc = match.group('CompLoc')

        if comp_coords_01[0] == '+':
            comp_coords_01 = int(comp_coords_01[1:])
        elif comp_coords_01[0] == '-':
            comp_coords_01 = int(comp_coords_01[1:]) * -1
        else:
            raise Exception('Something went wrong when parsing relative coordinates')
        
        if comp_coords_02[0] == '+':
            comp_coords_02 = int(comp_coords_02[1:])
        elif comp_coords_02[0] == '-':
            comp_coords_02 = int(comp_coords_02[1:]) * -1
        else:
            raise Exception('Something went wrong when parsing relative coordinates')

        
        instructions.append({
            'Location' : location,
            'Type' : 2,
            'Comp_Loc' : comp_loc,
            'Comp_Coord_1' : comp_coords_01,
            'Comp_Coord_2' : comp_coords_02})

        # Reverse connection:
        instructions.append({
            'Location' : comp_loc,
            'Type' : 2,
            'Comp_Loc' : location,
            'Comp_Coord_1' : comp_coords_01*-1,
            'Comp_Coord_2' : comp_coords_02*-1})

    def find_location(location_name):
        location = next((loc for loc in locations if loc['Location'] == location_name), None)

        if location_name not in checked:
            checked.append(location_name)
            if location is None:
                local_instructions = [inst for inst in instructions if inst['Location'] == location_name]
                if len(local_instructions) == 0:
                    raise Exception(f"Looking for a location that doesn't exist. ({location_name})")
        
                for instruction in local_instructions:
                    if instruction['Type'] == 0:
                        # We know where it at
                        Coord_1 = instruction['Coord_1']
                        Coord_2 = instruction['Coord_2']
                        location = {
                            'Location' : location_name,
                            'Coord_1' : Coord_1,
                            'Coord_2' : Coord_2
                        }
        
                    elif instruction['Type'] == 1:
                        # We know where it between
                        between_1 = find_location(instruction['Between1'])
                        between_2 = find_location(instruction['Between2'])
        
                        if between_1 != None and between_2 != None:
                            #Loop prevention
                            Coord_1 = int((between_1['Coord_1']+between_2['Coord_1'])/2)
                            Coord_2 = int((between_1['Coord_2']+between_2['Coord_2'])/2)
                            location = {
                                'Location' : location_name,
                                'Coord_1' : Coord_1,
                                'Coord_2' : Coord_2
                            }
        
                    elif instruction['Type'] == 2:
                        # We know it's relative location
                        # Step 1, find relative location
                        rel_loc = find_location(instruction['Comp_Loc'])
        
                        #Step 1.5, loopcheck
                        if rel_loc != None:
                            Coord_1 = rel_loc['Coord_1'] + instruction['Comp_Coord_1']
                            Coord_2 = rel_loc['Coord_2'] + instruction['Comp_Coord_2']
        
                            location = {
                                'Location' : location_name,
                                'Coord_1' : Coord_1,
                                'Coord_2' : Coord_2
                            }
                    elif instruction['Type'] == 3:
                        # We know a location in the center and one across form it
                        Center = find_location(instruction['Center'])
                        Across = find_location(instruction['Across'])
                        
                        if Center != None and Across != None:
                            #Loop prevention
                            Coord_1 = Across['Coord_1']-Center['Coord_1']
                            Coord_2 = Across['Coord_2']-Center['Coord_2']
                            location = {
                                'Location' : location_name,
                                'Coord_1' : Coord_1,
                                'Coord_2' : Coord_2
                            }
                    else:
                        raise Exception("Invalid Instruction")
        
                    if location != None:
                        locations.append(location)
        if location is None:
            pass
        return location

    # Find X
    x_loc = find_location("X")

    if DEBUG:
        for location in locations:
            DEBUG_log += f'{location['Location']} is at {location['Coord_1']},{location['Coord_2']}\n' 

    if x_loc is None:
        return None
    else:
        return(f"The big X was found at location {x_loc['Coord_1']},{x_loc['Coord_2']}")
    


#result = task2_attempt_whatever(input)
try:
    #result = task1(input)
    result = task2_attempt_whatever(input)
except Exception as e:
    print(e)

time.sleep(1)
end = time.time()
if DEBUG:
    with open(os.path.join(root, 'debug_log.txt'), 'w') as out:
        out.write(DEBUG_log)

print(f"Result: {result} reached in {end - start} seconds")

