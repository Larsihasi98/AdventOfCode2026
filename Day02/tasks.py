import os
import numpy as np

Day = 2
test=False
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
    'r': 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

def task01(input):
    distance = 0
    position = 0

    for signal in input:
        next_pos = order[signal]
        if next_pos > position:
            distance += (next_pos - position)
        elif next_pos < position:
            distance += (next_pos - position + 6) #adding 6 to make up for the completed turn
        elif next_pos == position:
            distance += 6
        position = next_pos
    return distance
    
def reorder_input(input):
    #count inputs:
    counted_input = np.zeros(6)
    pos_to_sig_order = {v : k for k, v in order.items()} #https://www.geeksforgeeks.org/python/how-to-reverse-a-dictionary-in-python/
    for signal in input:
        counted_input[order[signal]] +=1
    #print(counted_input)
    #For maximum distance, we start with all pos 0 commands, than go down to all pos 5 commands and so on until we reach all pos 1 commands. That way we should only have 6 distance commands and 1 5 distance command per colour switch
    ordered_input = ''
    for i in range (0,6):
        pos = (0-i)%6
        signal = pos_to_sig_order[pos]
        for j in range (0, int(counted_input[pos])):
            ordered_input += signal
    
    return ordered_input

def task02(input):
    input = reorder_input(input)
    distance = 0
    position = 0
    for signal in input:
        next_pos = order[signal]
        if next_pos > position:
            distance += (next_pos - position)
        elif next_pos < position:
            distance += (next_pos - position + 6) #adding 6 to make up for the completed turn
        elif next_pos == position:
            distance += 6
        position = next_pos
    return distance

print(task02(input))