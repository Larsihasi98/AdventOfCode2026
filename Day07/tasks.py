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
    
# def task01(input):
#     global DEBUG_log
#     import queue
#     # Set up regexes:
#     r_is_at = r'(?P<Location>\S*) is at (?P<Coords>\d*,\d*)'
#     r_is_between = r'(?P<Location>\S*) is between (?P<Between1>\S*) and (?P<Between2>\S*)'
#     r_is_compared = r'(?P<Location>\S*) is (?P<CompCoords>[+-]\d*,[+-]\d*) from (?P<CompLoc>\S*)'

#     locations = []
#     #Locations with known coordinates:
#     matches = re.finditer(r_is_at, input)
#     for match in matches:
#         location = match.group('Location')
#         coords = match.group('Coords').split(',')
#         locations.append({
#             'Location' : location,
#             'Known' : True,
#             'Coord_1' : int(coords[0]),
#             'Coord_2' : int(coords[1])
#         })

#     location_queue = queue.SimpleQueue()
#     matches = re.finditer(r_is_between, input)
#     for match in matches:
#         location = match.group('Location')
#         between_1 = match.group('Between1')
#         between_2 = match.group('Between2')

#         locations.append({
#             'Location' : location,
#             'Known' : False,
#             'Coord_1' : 0,
#             'Coord_2' : 0
#         })

#         location_queue.put({
#             'Location' : location,
#             'Type' : 0,
#             'args': {'Between1' : between_1, 'Between2' : between_2}
#         })

#     matches = re.finditer(r_is_compared, input)
#     for match in matches:
#         location = match.group('Location')
#         comp_coords = match.group('CompCoords').split(',')
#         comp_loc = match.group('CompLoc')

#         locations.append({
#             'Location' : location,
#             'Known' : False,
#             'Coord_1' : 0,
#             'Coord_2' : 0
#         })

#         location_queue.put({
#             'Location' : location,
#             'Type' : 1,
#             'args': {'Comp_Loc' : comp_loc, 'Comp_Coord_1' : comp_coords[0], 'Comp_Coord_2' : comp_coords[1]}
#         })

#     # We continue to go through the queue until we managed to solve all locations.
#     yet_to_check = location_queue.qsize()
#     while not location_queue.empty() and yet_to_check > 0:
#         next_task = location_queue.get()
#         current_loc = next((loc for loc in locations if loc['Location'] == next_task['Location']), None)
#         instruction = next_task['Type']
#         arguments = next_task['args']
#         managed_to_locate = False
#         unrelated_instruction = False
#         located_coord_1 = 0
#         located_coord_2 = 0

#         if instruction == 0:
#             # It's an inbetween instruction
#             between_1 = next((loc for loc in locations if loc['Location'] == arguments['Between1']), None)
#             between_2 = next((loc for loc in locations if loc['Location'] == arguments['Between1']), None)
#             if between_1 == None or between_2 == None:
#                 unrelated_instruction = True
#             elif between_1['Known'] and between_2['Known']:
#                 # 1 and 2 are known so we must be in the middle
#                 located_coord_1 = int((int(between_1['Coord_1'])+int(between_2['Coord_1']))/2)
#                 located_coord_2 = int((int(between_1['Coord_2'])+int(between_2['Coord_2']))/2)
#                 managed_to_locate = True               
#                 yet_to_check = location_queue.qsize()*2

#         elif instruction == 1:
#             #It's a relative location
#             rel_loc = next((loc for loc in locations if loc['Location'] == arguments['Comp_Loc']), None)
#             if rel_loc == None:
#                 unrelated_instruction = True
#             elif rel_loc['Known']:
#                 # We can place this now:
#                 rel_coord_1 = arguments['Comp_Coord_1']
#                 rel_coord_2 = arguments['Comp_Coord_2']
#                 if rel_coord_1[0] == '+':
#                     rel_coord_1 = int(rel_coord_1[1:])
#                 elif rel_coord_1[0] == '-':
#                     rel_coord_1 = int(rel_coord_1[1:]) * -1
#                 else:
#                     raise Exception('Something went wrong when parsing relative coordinates')

#                 if rel_coord_2[0] == '+':
#                     rel_coord_2 = int(rel_coord_2[1:])
#                 elif rel_coord_2[0] == '-':
#                     rel_coord_2 = int(rel_coord_2[1:]) * -1
#                 else:
#                     raise Exception('Something went wrong when parsing relative coordinates')

#                 located_coord_1 = rel_loc['Coord_1'] + rel_coord_1
#                 located_coord_2 = rel_loc['Coord_2'] + rel_coord_2
#                 managed_to_locate = True
        
#         if managed_to_locate:
#             current_loc['Known'] = True
#             current_loc['Coord_1'] = located_coord_1
#             current_loc['Coord_2'] = located_coord_2
#             yet_to_check = location_queue.qsize()*2

#         else:
#             # Append current task back into the queue.
#             # We could make it more efficient by trying to insert it immediately behind the currently missing locations, but this feels easier
#             if not unrelated_instruction:
#                 location_queue.put(next_task)
#             yet_to_check -= 1

#     if DEBUG:
#         for location in locations:
#             DEBUG_log += f'Location "{location['Location']} is at Coordinates {location['Coord_1']},{location['Coord_2']}\n' 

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
        

try:
    result = task1(input)
except Exception as e:
    print(e)

time.sleep(1)
end = time.time()
if DEBUG:
    with open(os.path.join(root, 'debug_log.txt'), 'w') as out:
        out.write(DEBUG_log)

print(f"Result: {result} reached in {end - start} seconds")

