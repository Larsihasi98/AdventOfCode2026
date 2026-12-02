import os
Day = 1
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

def task01(input):
    #turn_input_into list:
    IDs = input.split()
    IDs.sort()
    IDs_counted = {}
    i = 0
    current = -1
    count = 0
    while i < len(IDs):
        if current < 0:
            current = int(IDs[i])
            count = 1
        elif int(IDs[i]) == current:
            count += 1
        elif int(IDs[i]) != current:
            IDs_counted.update({f"{current}" : count})
            current = int(IDs[i])
            count = 1
        i += 1
    #Last element in list reached, still needs to be appended
    IDs_counted.update({f"{current}" : count})
    print(IDs_counted)
    sorted_IDs = dict(sorted(IDs_counted.items(), reverse = True, key = lambda item: item[1]))
    keys_sorted = []
    values_sorted = []
    for k, v in sorted_IDs.items():
        keys_sorted.append(k)
        values_sorted.append(v)
    #keys sorted: IDs sorted by how often they appear
    #values sorted: The values associated with them. Using the same index, you can get a value for a key.

    #take 3 most common IDs:
    ID_0 = int(keys_sorted[0])
    ID_1 = int(keys_sorted[1])
    ID_2 = int(keys_sorted[2])

    print(f"The three most common IDs are {ID_0} (Appears {values_sorted[0]} times), {ID_1} (Appears {values_sorted[1]} times) and {ID_2} (Appears {values_sorted[2]} times), ")
    return (ID_0 * ID_1 * ID_2)

def task02(input):
    #turn_input_into list:
    IDs = input.split()
    IDs.sort()
    IDs_counted = {}
    i = 0
    current = -1
    count = 0
    while i < len(IDs):
        if current < 0:
            current = int(IDs[i])
            count = 1
        elif int(IDs[i]) == current:
            count += 1
        elif int(IDs[i]) != current:
            IDs_counted.update({f"{current}" : count})
            current = int(IDs[i])
            count = 1
        i += 1
    #Last element in list reached, still needs to be appended
    IDs_counted.update({f"{current}" : count})
    print(IDs_counted)
    sorted_IDs = dict(sorted(IDs_counted.items(), reverse = False, key = lambda item: item[1]))
    keys_sorted = []
    values_sorted = []
    for k, v in sorted_IDs.items():
        keys_sorted.append(k)
        values_sorted.append(v)
    #keys sorted: IDs sorted by how often they appear
    #values sorted: The values associated with them. Using the same index, you can get a value for a key.

    #take 3 most common IDs:
    ID_0 = int(keys_sorted[0])
    ID_1 = int(keys_sorted[1])
    ID_2 = int(keys_sorted[2])

    print(f"The three least common IDs are {ID_0} (Appears {values_sorted[0]} times), {ID_1} (Appears {values_sorted[1]} times) and {ID_2} (Appears {values_sorted[2]} times), ")
    return (ID_0 * ID_1 * ID_2)

print(task02(input))