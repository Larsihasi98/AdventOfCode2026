import os
import numpy as np
import re
import time

start = time.time()

Day = 5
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


operations = {
    '[A]' : 0,
    '[*A]': 1,
    '[/A]' : 2,
    '[A->B]' : 3,
    '[oct]' : 4,
    '[bksp]' : 5
}

def parse_input(input): # Takes input and returns array of the various buttons. Each button is a dictionary with the Operation and the (optional) parameters
    global DEBUG_log
    parsed_input = []
    regexes = [
        {'operation': 0, 'regex': r'\[(?P<A>\d)\]'},               # Regex 0 [A]
        {'operation': 1, 'regex': r'\[\*(?P<A>\d)\]'},              # Regex 1 [*A]
        {'operation': 2, 'regex': r'\[\/(?P<A>\d)\]'},             # Regex 2 [/A]
        {'operation': 3, 'regex': r'\[(?P<A>\d)->(?P<B>\d)\]'},    # Regex 3 [A->B]
        {'operation': 4, 'regex': r'\[oct\]'},                     # Regex 4 [oct]
        {'operation': 5, 'regex': r'\[bksp\]'}                     # Regex 5 [bksp]
        ]

    for regex in regexes:
        matches = re.finditer(regex['regex'], input)
        for match in matches:
            parsed_input.append({'operation' : regex['operation'], 'parameters' : match.groupdict()})
            if DEBUG:
                DEBUG_log += f"Found instance of operation {regex['operation']} in {match.group(0)}\n"
    if DEBUG:
        DEBUG_log += f"The Operations are: "
        for operation in parsed_input:
            if operation['operation'] == 0:
                DEBUG_log += f' [{operation['parameters']['A']}]'
            elif operation['operation'] == 1:
                DEBUG_log += f' [*{operation['parameters']['A']}]'
            elif operation['operation'] == 2:
                DEBUG_log += f' [/{operation['parameters']['A']}]'
            elif operation['operation'] == 3:
                DEBUG_log += f' [{operation['parameters']['A']}->{operation['parameters']['B']}]'
            elif operation['operation'] == 4:
                DEBUG_log += f' [oct]'
            elif operation['operation'] == 5:
                DEBUG_log += f' [bksp]'
        DEBUG_log += '\n'
    return parsed_input

def press_button(operation, input, parameters = None):
    if operation == 0: #[A]
        input = str(input)
        if input == '0':
            output = str(parameters['A'])
        else:
            output = input + str(parameters['A'])
    elif operation == 1: #[*A]
        output = input * int(parameters['A'])
    elif operation == 2: #[/A]
        output = input // int(parameters['A'])
    elif operation == 3: #[A->B]
        input = str(input)
        output = input.replace(str(parameters['A']), str(parameters['B']))
    elif operation == 4: #[oct]
        output = oct(input)[2:]
    elif operation == 5: #[bksp]
        input = str(input)
        if len(input) > 1:
            output = input[:-1]
        else:
            output = '0'

    return int(output)


def task01(input):
    global DEBUG_log
    buttons = parse_input(input)
    # Set up potential combinations:
    button_sequences = []
    for i in range(0, len(buttons)):
        button_sequences.append([i])
        # button sequence length 1
    for i in range(0, len(buttons)):
        for j in range(0, len(buttons)):
            button_sequences.append([i,j])
            # button sequence length 2
    for i in range(0, len(buttons)):
            for j in range(0, len(buttons)):
                for k in range(0, len(buttons)):
                    button_sequences.append([i,j,k])
                    # button sequence length 3
                
    #Get results
    results = []
    for sequence in button_sequences:
        result = 0
        if DEBUG:
            DEBUG_log += f'Looking into button_sequence '
            for button in sequence:
                operation = buttons[button]
                if operation['operation'] == 0:
                    DEBUG_log += f' [{operation['parameters']['A']}]'
                elif operation['operation'] == 1:
                    DEBUG_log += f' [*{operation['parameters']['A']}]'
                elif operation['operation'] == 2:
                    DEBUG_log += f' [/{operation['parameters']['A']}]'
                elif operation['operation'] == 3:
                    DEBUG_log += f' [{operation['parameters']['A']}->{operation['parameters']['B']}]'
                elif operation['operation'] == 4:
                    DEBUG_log += f' [oct]'
                elif operation['operation'] == 5:
                    DEBUG_log += f' [bksp]'
            DEBUG_log += '\n'
        for button in sequence:
            if DEBUG:
                DEBUG_log += f'- {result}'
            operation = buttons[button]
            result = press_button(operation=operation['operation'], input=result, parameters=operation['parameters'])
            if DEBUG:
                DEBUG_log += f' --> {result}\n'

        results.append(result)
    #remove duplicates:
    results = list(set(results))
    results.sort()
    output = sum(results)
    if DEBUG:
        DEBUG_log += f"Possible Numbers:\n{results}\nFor a sum of {output}\n"
    return output

def task02(input):
    global DEBUG_log
    output = 0
    buttons = parse_input(input)
    # Set up potential combinations:
    numbers_reached = [0]
    current_numbers = [0]
    while len(current_numbers) > 0:
        next_numbers = []
        for number in current_numbers:
            for button in buttons:
                next_number = press_button(button['operation'], number, button['parameters'])
                if (not next_number in numbers_reached) and (len(str(next_number)) < 5):
                    numbers_reached.append(next_number)
                    next_numbers.append(next_number)
        current_numbers = next_numbers
    output = sum(numbers_reached)
    return output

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

