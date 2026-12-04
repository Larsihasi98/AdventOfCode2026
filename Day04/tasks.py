import os
import numpy as np
import time

start = time.time()

Day = 4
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


order = {
    '?' :-1,
    'r': 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

reverse_order = {
    '-1': '?',
    '0': 'r',
    '1': 'o',
    '2': 'y',
    '3': 'g',
    '4': 'b',
    '5': 'v'
}

def parse_input(input):
    parsed_input = []
    for line in input.split():
        barcode = []
        for symbol in line:
            if symbol == '?':
                barcode.append(-1)
            else:
                barcode.append(order[symbol])
        parsed_input.append(barcode)

    if DEBUG:
        global DEBUG_log
        DEBUG_log += 'Input:\n'
        for barcode in parsed_input:
            for icon in barcode:
                DEBUG_log+=reverse_order[str(icon)]
            DEBUG_log += '\n'
    
    return parsed_input



def find_instructions(barcode):
    def check_code(barcode, instruction):
        code_correct = True
        
        i = 0
        while code_correct and i < len(barcode):
            if barcode[i] >= 0:
                if barcode[i] != instruction[i%len(instruction)]:
                    code_correct = False
            i += 1

        return code_correct
    
    global DEBUG_log
    instruction_found = False
    shortest_instruction = []
    potential_codes = [[]]
    if DEBUG:
        DEBUG_log+= f"Looking for matching instructions for code "
        for symbol in barcode:
            DEBUG_log += f"{reverse_order[str(symbol)]}"
        DEBUG_log+="\n"
    
    while not instruction_found:
        #Set up next instruction
        new_codes = []
        for potential_code in potential_codes:
            test = 'test'
            index = len(potential_code)
            next_instruction = int(barcode[index])
            if next_instruction >= 0:
                potential_code.append(next_instruction)
            else:
                code_base = potential_code.copy()
                potential_code.append(0)
                for i in range (1, 6):
                    new_code = code_base.copy()
                    new_code.append(i)
                    new_codes.append(new_code)
        for code in new_codes:
            potential_codes.append(code)
        #Test all existing codes:
        for potential_code in potential_codes:
            if DEBUG:
                DEBUG_log += f' - checking '
                for instruction in potential_code:
                    DEBUG_log += f'{reverse_order[str(instruction)]}'
                DEBUG_log += f'\n'
            if check_code(barcode, potential_code):
                instruction_found = True
                shortest_instruction = potential_code
                break

    if DEBUG:
        DEBUG_log += f"Shortest Instruction is: "
        for instruction in potential_code:
            DEBUG_log += f'{reverse_order[str(instruction)]}'
        DEBUG_log += f'\n'
    return shortest_instruction

def find_instructions_efficiently(barcode):
    def check_code(barcode, instruction):
        code_correct = True
        local_instruction = instruction.copy()
        i = 0
        while code_correct and i < len(barcode):
            instr_index = i%len(instruction)
            if barcode[i] >= 0:
                if local_instruction[instr_index] >=0:
                    #regular comparison
                    if barcode[i] != local_instruction[instr_index]:
                        code_correct = False
                else:
                    #set value in instruction to the needed one
                    local_instruction[instr_index] = barcode[i]
            i += 1

        return (code_correct, local_instruction)
    
    global DEBUG_log
    instruction_found = False
    shortest_instruction = []
    potential_instruction = []
    if DEBUG:
        DEBUG_log+= f"Looking for matching instructions for code "
        for symbol in barcode:
            DEBUG_log += f"{reverse_order[str(symbol)]}"
        DEBUG_log+="\n"

    while not instruction_found:
        #Set up next instruction
        index = len(potential_instruction)
        next_instruction = int(barcode[index])
        potential_instruction.append(next_instruction)

        #Test_code:
        if DEBUG:
            DEBUG_log += f' - checking '
            for instruction in potential_instruction:
                DEBUG_log += f'{reverse_order[str(instruction)]}'
            DEBUG_log += f'\n'
        (instruction_found, full_instruction) = check_code(barcode, potential_instruction)
        if instruction_found == True:
            shortest_instruction = full_instruction

    if DEBUG:
        DEBUG_log += f"Shortest Instruction is: "
        for instruction in shortest_instruction:
            DEBUG_log += f'{reverse_order[str(instruction)]}'
        DEBUG_log += f'\n'
    return shortest_instruction

def task01(input):
    global DEBUG_log
    output = 0
    for code in input:
        output += len(find_instructions_efficiently(code))
    return output

def task02(input):
    global DEBUG_log
    #I'm not proud of this one but I mean, if it works it works
    giant_barcode = []
    for barcode in input:
        giant_barcode += barcode

    output = len(find_instructions_efficiently(giant_barcode))
    
    return output

#Day 4:
input = parse_input(input)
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

