with open('input/day_01.txt', 'r') as file_object:
    input_text = file_object.read()
floor = 0
for i in input_text:
    if i == '(':
        floor = floor + 1
    elif i == ')':
        floor = floor - 1

print(F'The instructions take Santa to floor {floor}')

position = 0
floor = 0
for i in input_text:
    position = position + 1
    if i == '(':
        floor = floor + 1
    elif i == ')':
        floor = floor - 1

    if floor == -1:
        break
print(f'Santa first enter basement at position {position}')