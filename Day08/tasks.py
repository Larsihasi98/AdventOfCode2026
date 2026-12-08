import os
import numpy as np
import re
import time
import math

start = time.time()

Day = 8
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



def task1(input):
    def extend_string(string_in, step):
        sub_string = []
        for i in range (0, step):
            sub_string+=string_in[step+i-1]

        string_out = string_in
        for i in range(0, len(sub_string)):
            string_out += sub_string[len(sub_string)-i-1]

        return string_out

    global DEBUG_log
    parser = re.compile(r'Seed: (?P<seed>\S*)\nPassword start: (?P<start>\d*)\nPassword length: (?P<length>\d*)$')
    match = parser.search(input)
    seed = match['seed']
    start = int(match['start'])
    length = int(match['length'])
    step = 0
    current_str = ""

    while len(current_str) < start+length:
        #Extend String
        if step == 0:
            current_str = seed
        else:
            current_str = extend_string(current_str, step)

        if DEBUG:
            DEBUG_log+= f'Step {step}:\n{current_str}\n'

        step += 1

    password = current_str[start-1:start-1+length]

    return password

def task2(input):
    # thp this is more efficient than part 1, it breaks aswell past 100000000
    global DEBUG_log
    parser = re.compile(r'Seed: (?P<seed>\S*)\nPassword start: (?P<start>\d*)\nPassword length: (?P<length>\d*)$')
    match = parser.search(input)
    seed = match['seed']
    start = int(match['start'])
    length = int(match['length'])
    step = 0
    current_str = ""
    current_extension = ''

    while len(current_str) < start+length:
        #Extend String
        if step == 0:
            current_str = seed
        else:
            current_extension = current_str[step-1] + current_extension
            current_str = current_str + current_extension

        if DEBUG:
            DEBUG_log+= f'Step {step}:\n{current_str}\n'

        step += 1

    password = current_str[start-1:start-1+length]

    return password

def task2_attempt_2(input):
    #figure out the length of the final string and then just go backwards from there what the last added stuff must be
    global DEBUG_log
    parser = re.compile(r'Seed: (?P<seed>\S*)\nPassword start: (?P<start>\d*)\nPassword length: (?P<length>\d*)$')
    match = parser.search(input)
    seed = match['seed']
    start = int(match['start'])
    length = int(match['length'])

    #Find final length:
    final_length = 0
    step = 0
    step_size = 0
    while final_length < start+length:
        step +=1
        step_size += step
        final_length = len(seed)+ step_size
    last_extension_length = step
    relevant_size = final_length-start+1
    #last_extensuin_start_index = step
    if DEBUG:
        print(f'Final length is {final_length} after {step} steps.\nWe are looking at the last {relevant_size} digits')
        print(f'Our start is {start} our length is {length}')

    # Get end string:
    current_str = ""
    current_extension = ''
    # The end_string will be the string starting at last_extension_start_index and going for last_extension_length
    step = 0
    current_extension = ''
    while len(current_str) < (2*last_extension_length-1):
        #Extend String
        if step == 0:
            current_str = seed
        else:
            current_extension = current_str[step-1:step-1+step]
            current_extension = current_extension[::-1]
            current_str = current_str + current_extension
        step +=1
    
    #check if we have enough information:
    relevant_string = ''
    current_extension_to_check = last_extension_length
    while len(relevant_string) < relevant_size:
        next_ext_to_add = current_str[(current_extension_to_check-1):(2*current_extension_to_check-1)]
        relevant_string = next_ext_to_add[::-1] + relevant_string
        current_extension_to_check -= 1

    if DEBUG:
        DEBUG_log += f"The relevant end of the final string we need to check should be:\n{relevant_string}\n"

    relevant_slice = relevant_string[len(relevant_string)-relevant_size:]
    if DEBUG:
        DEBUG_log += f"Cutting down to our start that would be {relevant_slice}"


    # We need to find the right slice of the extension
    start_index = len(relevant_string)-(final_length-start)-1
    password = relevant_string[start_index:start_index+length]

    return f"The password is {password}.\nIt starts at {start_index} of our last relevant part."

# print(task2_attempt_2(input))
try:
    # print(task1(input))
    result = task2_attempt_2(input)
except Exception as e:
    print(e)

time.sleep(1)
end = time.time()
if DEBUG:
    with open(os.path.join(root, 'debug_log.txt'), 'w') as out:
        out.write(DEBUG_log)

print(f"Result: {result} reached in {end - start} seconds")

