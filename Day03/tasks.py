import os
import numpy as np
import time

start = time.time()

Day = 3
test=False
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

def parse_input(input):
    #turn input into an array of 1 and 0
    global DEBUG_log
    output = []
    for line in input.split():
        out_line = []
        for symbol in line:
            if symbol == '#':
                out_line.append(1)
            elif symbol == '.':
                out_line.append(0)
            else:
                raise SyntaxError('Error when parsing input')
        output.append(out_line)
    if DEBUG:
        debug_str = ' '
        for x in range(0, len(output)):
            debug_str += str(x)
        debug_str += '\n'
        y=0
        for line in output:
            debug_str += str(y)
            for symbol in line:
                debug_str += f"#" if symbol==1 else f'*'
            debug_str += '\n'
            y+=1
        DEBUG_log += debug_str
    return output

def task01(input):
    global DEBUG_log
    squares_found = 0
    height = len(input)
    width = len(input[0])
    for y in range(0, height):
        for x in range(0, width):
            if DEBUG:
                DEBUG_log += f'checking {x}/{y}...\n'
            if input[y][x] == 1:
                #found a tree. Check for square:
                if DEBUG:
                    DEBUG_log += f'Found tree at {x}/{y}\n'
                max_size_of_square = min(height - y, width - x)
                if DEBUG:
                    DEBUG_log += f'maximum square size is {max_size_of_square}\n'
                for i in range(1, max_size_of_square):
                    #Start lookign 1 square to the lower right, as that is the minimum size of our square
                    if(DEBUG):
                        DEBUG_log += f"checking opposite corner at {x+i}/{y+i}...\n"
                    if input[y+i][x+i] == 1:
                        #potential square. Check corners:
                        if(DEBUG):
                            DEBUG_log += f"Tree found at opposite corner of {x+i}/{y+i}. Checking remaining corners\n"
                        if input[y][x+i] == 1 and input[y+i][x] == 1:
                            #we found a square
                            if DEBUG:
                                DEBUG_log += f"square found at coordinates {x}/{y} to {x+i}/{y+i}\n"
                            squares_found += 1
                    # if we didn't find a square, just move along to check the other coordinates.
                    # We should never check the same potential square twice
    if DEBUG:
        DEBUG_log += f"We found a total of {squares_found} squares"
    return squares_found

def task02(input):
    global DEBUG_log
    squares_found = 0
    height = len(input)
    width = len(input[0])
    for y in range(0, height):
        for x in range(0, width):
            if DEBUG:
                DEBUG_log += f'checking {x}/{y}...\n'
            if input[y][x] == 1:
                #found a tree. Check for square:
                if DEBUG:
                    DEBUG_log += f'Found tree at {x}/{y}\n'
                if DEBUG:
                    DEBUG_log += f'maximum width is {width-x}. maximum height is {height-y}\n'
                for y_offset in range(0, height-y):
                    for x_offset in range(1, width-x):
                        #Checking each potential "upper right corner"
                        if(DEBUG):
                            DEBUG_log += f"checking upper right corner at {x+x_offset}/{y+y_offset}...\n"
                        if input[y+y_offset][x+x_offset] == 1:
                            #potential square. Check corners:
                            if(DEBUG):
                                DEBUG_log += f"Tree found at opposite corner of {x+x_offset}/{y+y_offset}. Checking remaining corners of {x-y_offset}/{y+x_offset} and {x+x_offset-y_offset}/{y+x_offset+y_offset}\n"
                            #check if remain within coordinates
                            if(x-y_offset >= 0 and y + x_offset + y_offset < height):
                                if input[y+x_offset][x-y_offset] == 1 and input[y+x_offset+y_offset][x+x_offset-y_offset] == 1:
                                    #we found a square
                                    if DEBUG:
                                        DEBUG_log += f"square found at coordinates {x}/{y}, {x+x_offset}/{y+y_offset}, {x-y_offset}/{y+x_offset}, {x+x_offset-y_offset}/{y+x_offset+y_offset}\n"
                                    squares_found += 1
                                else:
                                    if DEBUG:
                                        DEBUG_log += f"No matching corners\n"
                                    pass
                            else:
                                if DEBUG:
                                    DEBUG_log += f"Square would be out of coordinates\n"
                                    pass
                        # if we didn't find a square, just move along to check the other coordinates.
                        # We should never check the same potential square twice
    if DEBUG:
        DEBUG_log += f"We found a total of {squares_found} squares"
    return squares_found

input = parse_input(input)

result = task02(input)
time.sleep(1)
end = time.time()
print(f"Result: {result} reached in {end - start} seconds")

if DEBUG:
    with open(os.path.join(root, 'debug_log.txt'), 'w') as out:
        out.write(DEBUG_log)