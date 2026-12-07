import os
import numpy as np
import re
import time
import math

start = time.time()

Day = 6
test= False   
DEBUG = False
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

def task02(input):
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
    grid_in = []
    for line in input.split('\n'):
        start,connections = line.split('-')
        # add connections to grid
        for connection in connections.split(','):
            extend_grid(grid_in, start, connection)

    if DEBUG:
        DEBUG_log += f"Connections:\n"
        for i in range(0, len(grid_in)):
            light = grid_in[i]
            DEBUG_log += f"- ID: {i}, Light {light['value']} is connected to: "
            for connection in light['connections']:
                DEBUG_log += f" {connection['value']}(ID:{connection['id']}), "
            DEBUG_log += f'\n'
    
    # ordered_grids = []
    # def build_ordered_grid(grid, in_left = None, coord_left = [0,0], in_right = None, coord_right = [0,0]):
    #     (xl, yl) = coord_left
    #     (xr, yr) = coord_right
    #     if in_left is not None:
    #         left_next = []
    #         for connection in in_left['connections']:
    #             if (xl == 0): #one previous to the right
    #                 if (connection['value'] != grid[xl][yl-1])
    #                     left_next.append(connection)
    #             elif (yl == 0): #one previous to the left
    #                 if (connection['value'] != grid[xl-1][yl])
    #                     left_next.append(connection)
    #             else #two previous ones (the first corner is always filled in)
    #                 if (connection['value'] != grid[xl][yl-1]) and (connection['value'] != grid[xl-1][yl])
    #                     left_next.append(connection)
    #     if in_right is not None:
    #         right_next = []
    #         for connection in in_right['connections']:
    #             if (xl == 0): #one previous to the right
    #                 if (connection['value'] != grid[xl][yl-1])
    #                     right_next.append(connection)
    #             elif (yl == 0): #one previous to the left
    #                 if (connection['value'] != grid[xl-1][yl])
    #                     right_next.append(connection)
    #             else #two previous ones (the first corner is always filled in)
    #                 if (connection['value'] != grid[xl][yl-1]) and (connection['value'] != grid[xl-1][yl])
    #                     right_next.append(connection)

    #     #Find common next
    #     common_one = None
    #     left_one = None
    #     right_one = None
    #     for candidateL in left_next:
    #         for candidateR in right_next:
    #             if candidateL['Value'] == candidateR['value']:
    #                 common_one = candidateR
    #     if common_one == None:
    #         raise Exception("Something went wrong with finding a common next candidate")
    #     if left_next[0]['Value'] == common_one['value']:


        

    #Start at a corner
    corner = None
    for light in grid_in:
        if len(light['connections']) == 2:
            #we found a corner
            corner = light
            break
    size = int(math.sqrt(len(grid_in)))
    ordered_grid = [[0 for y in range(size)] for x in range(size)]

    #ordered_grid[0][0] = light['value']

    # realised there is a much easier way to do this
    current_light = corner
    next_row_start = None
    for x in range(0, size):
        for y in range(0, size):
            check_str = current_light['value']
            check_int = int(current_light['value'])
            pass
            ordered_grid[x][y] = check_int
            if x == 0:
                if y == 0:
                    #start in corner, we go to option 1 of our connections:
                    next = grid_in[corner['connections'][0]['id']]
                    next_row_start = grid_in[corner['connections'][1]['id']]
                elif y == size-1:
                    #we jump into the next row
                    next = next_row_start
                elif y == size-2:
                    # next one only got 2 connections
                    for connection in current_light['connections']:
                        candidate = grid_in[connection['id']]
                        if len(candidate['connections']) == 2 and (int(candidate['value']) != ordered_grid[x][y-1]):
                            next = candidate
                else:
                    #we go to the one with 3 connections that we didn't visit already
                    for connection in current_light['connections']:
                        candidate = grid_in[connection['id']]
                        if len(candidate['connections']) == 3 and (int(candidate['value']) != ordered_grid[x][y-1]):
                            next = candidate
                        else:
                            pass
            else:
                if y < size-1:
                    # takt the one that is connected to the top right corner
                    for connection in current_light['connections']:
                        candidate = grid_in[connection['id']]
                        if int(candidate['value']) != ordered_grid[x-1][y]: #don't take the top one
                            for candidates_connection in candidate['connections']:
                                if int(candidates_connection['value']) == ordered_grid[x-1][y+1]:
                                    #we found our next one
                                    next = candidate
                elif y == size-1:
                    if x == size-1:
                        next = None #we done!
                    else:
                        next = next_row_start

                #set next_row start if first in row:
                if y == 0 and x < size-1:
                    for connection in current_light['connections']:
                        candidate = grid_in[connection['id']]
                        if int(candidate['value']) != ordered_grid[x-1][y] and int(candidate['value']) != int(next['value']):
                            next_row_start = candidate

            current_light = next

    #Create rotated and flipped arrays
    def rotate_grid(grid_in):
        grid_out = [[0 for y in range(len(grid_in))] for x in range(len(grid_in))]
        for x in range(0, len(grid_in)):
            for y in range(0, len(grid_in)):
                grid_out[len(grid_in)-y-1][x] = grid_in[x][y]
        return grid_out

    def flip_grid(grid_in):
        grid_out = [[0 for y in range(len(grid_in))] for x in range(len(grid_in))]
        for x in range(0, len(grid_in)):
            for y in range(0, len(grid_in)):
                grid_out[y][x] = grid_in[x][y]
        return grid_out


    grids = []
    grids.append(ordered_grid)
    grids.append(rotate_grid(grids[0]))
    grids.append(rotate_grid(grids[1]))
    grids.append(rotate_grid(grids[2]))
    grids.append(flip_grid(grids[0]))
    grids.append(flip_grid(grids[1]))
    grids.append(flip_grid(grids[2]))
    grids.append(flip_grid(grids[3]))

    if DEBUG:
        for i in range(0, len(grids)):
            DEBUG_log += f'Possible grid {i}:\n'
            for y in range(0, len(grids[i])):
                DEBUG_log += f'-'
                for x in range(0, len(grids[i])):
                    DEBUG_log += f'{grids[i][x][y]}-'
                DEBUG_log += f'\n'
            DEBUG_log += '\n'


    #We have our grids, now check which (if any) are the right one

    correct_grid = None
    correct_offset = []
    coords1 = None
    coords2 = None
    coords3 = None
    if(test):
        coords1 = [11,20]
        coords2 = [10,22]
        coords3 = [12,20]

    else:
        coords1 = [47,30]
        coords2 = [29,59]
        coords3 = [56,35]

    for i in range(0, len(grids)):
        grid = grids[i]  
        #find 1,2 and 3:
        local_1 = [0,0]
        local_2 = [0,0]
        local_3 = [0,0]
        for y in range(0, len(grid)):
            for x in range(0, len(grid)):
                xy = grid[x][y]
                if grid[x][y] == 1:
                    local_1 = [x,y]
                elif grid[x][y] == 2:
                    local_2 = [x,y]
                elif grid[x][y] == 3:
                    local_3 = [x,y]

        x_offset = local_1[0]-coords1[0]
        y_offset = local_1[1]-coords1[1]

        #check if 2 and 3 fit:
        two_fits = False
        three_fits = False
        if (local_2[0] - x_offset == coords2[0]):
            if (local_2[1] - y_offset == coords2[1]):
                two_fits = True
                # 2 is correct
        if local_3[0] - x_offset == coords3[0]:
            if local_3[1] - y_offset == coords3[1]:
                three_fits = True
                # 3 is also correct
        if three_fits and two_fits:    
            correct_grid = grid
            correct_offset = [x_offset, y_offset]
        else:
            two_fits = False
            three_fits = False

    #Find the coordinates for 7/2026:
    goal = ''
    goal_coords = [0,0]
    if test:
        goal = 7
    else:
        goal = 2026
    for y in range(0, len(grid)):
        for x in range(0, len(grid)):
            if correct_grid[x][y] == goal:
                goal_coords = [x-correct_offset[0],y-correct_offset[1]]
    
    return f'The coordinates for light {goal} are {goal_coords[0]},{goal_coords[1]}'



#result = task02(input)
try:
    result = task02(input)
except Exception as e:
    print(e)


time.sleep(1)
end = time.time()
if DEBUG:
    with open(os.path.join(root, 'debug_log.txt'), 'w') as out:
        out.write(DEBUG_log)

print(f"Result: {result} reached in {end - start} seconds")

