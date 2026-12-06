import os
import numpy as np
import re
import time

start = time.time()

Day = 6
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

# Task 01
def task01(input):
    global DEBUG_log
    def extend_grid(grid, start, end):
        startpoint = -1
        endpoint = -1
        i = 0
        while (startpoint < 0 or endpoint < 0 ) and i < len(grid):
            current_light = grid[i]
            if current_light['value'] == start:
                startpoint = i
            elif current_light['value'] == end:
                endpoint = i
            i += 1

        if startpoint < 0 and endpoint < 0:
            #Both lights are not yet in grid
            grid.append({
                'value' : start,
                'connections' : [{'value' : end, 'id': len(grid)+1}],
                'distance' : -1 #Distance is a surprise tool that will help us later
            })
            grid.append({
                'value' : end,
                'connections' : [{'value' : start, 'id': len(grid)-1}],
                'distance' : -1
            })
        elif startpoint < 0 and endpoint >= 0:
            grid.append({
                'value' : start,
                'connections' : [{'value' : end, 'id': endpoint}],
                'distance' : -1
            })
            grid[endpoint]['connections'].append({'value' : start, 'id' : len(grid)-1})
        elif startpoint >= 0 and endpoint < 0:
            grid[startpoint]['connections'].append({'value' : end, 'id' : len(grid)})
            grid.append({
                'value' : end,
                'connections' : [{'value' : start, 'id': startpoint}],
                'distance' : -1
            })
        elif startpoint >= 0 and endpoint >= 0:
            grid[startpoint]['connections'].append({'value' : end, 'id' : endpoint})
            grid[endpoint]['connections'].append({'value' : start, 'id' : startpoint})
        else:
            raise Exception
        return None

    #parse input:
    grid = []
    for line in input.split('\n'):
        start,connections = line.split('-')
        # add connections to grid
        for connection in connections.split(','):
            extend_grid(grid, start, connection)

    if DEBUG:
        DEBUG_log += f"Connections:\n"
        for i in range(0, len(grid)):
            light = grid[i]
            DEBUG_log += f"- ID: {i}, Light {light['value']} is connected to: "
            for connection in light['connections']:
                DEBUG_log += f" {connection['value']}(ID:{connection['id']}), "
            DEBUG_log += f'\n'

    #how do we find the middle light? we determine the manhatten distance from the corners. The Light with the biggest distance must be the center
    # IMPORTANT: IDs != the number of the light. It's just the index they are saved in our array
    #find corners:
    to_check = []
    for light in grid:
        if len(light['connections']) == 2:
            #we found a corner
            light['distance'] = 0
            to_check.append(light)
    
    next_to_check = []
    finished = False
    while not finished:
        finished = True
        for light in to_check:
            #check if we visited the connections already. If not, measure distance and add new lights to check for next iteration
            for connection in light['connections']:
                connected_light = grid[connection['id']]
                if connected_light['distance'] < 0:
                    #first time visitng this light
                    connected_light['distance'] = light['distance'] + 1
                    next_to_check.append(connected_light) #next iteration continue from here amongst others
                    finished = False #seems like we aren't done yet afterall.
        to_check = next_to_check

    if DEBUG:
        DEBUG_log += f"Connections with distance:\n"
        for i in range(0, len(grid)):
            light = grid[i]
            DEBUG_log += f"- ID: {i}, Light {light['value']} is connected to: "
            for connection in light['connections']:
                DEBUG_log += f" {connection['value']}(ID:{connection['id']}), "
            DEBUG_log += f' this light is {light['distance']} from the center\n'

    #Find light with highest distance safed. it must be the center
    farthest_light = None
    for light in grid:
        if farthest_light == None:
            farthest_light = light
        elif light['distance'] > farthest_light['distance']:
            farthest_light = light
    return f'The light in the center is: {farthest_light['value']} with a distance of {farthest_light['distance']}'

#result = task01(input)
try:
    result = task01(input)
except Exception as e:
    print(e)


time.sleep(1)
end = time.time()
if DEBUG:
    with open(os.path.join(root, 'debug_log.txt'), 'w') as out:
        out.write(DEBUG_log)

print(f"Result: {result} reached in {end - start} seconds")

