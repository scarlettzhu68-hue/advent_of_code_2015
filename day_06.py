with open('input/day_06.txt', 'r') as file_object:
    instructions = file_object.read()
instructions = instructions.splitlines()
lit_lights = set()
dark_lights = set()
for a in range(1000):
    for b in range(1000):
        dark_lights.add((a,b))
def turn_on(a,b,c,d):
    for i in range(a,c+1):
        for j in range(b,d+1):
            lit_lights.add((i,j))
            dark_lights.discard((i,j))

def turn_off(a,b,c,d):
    for i in range(a,c+1):
        for j in range(b,d+1):
            lit_lights.discard((i, j))
            dark_lights.add((i, j))

def toggle(a,b,c,d):
    switch_lights = set()
    for i in range(a,c+1):
        for j in range(b,d+1):
            switch_lights.add((i,j))
    lit_lights.symmetric_difference_update(switch_lights)
    dark_lights.symmetric_difference_update(switch_lights)

for instruction in instructions:
    parts = instruction.split(' ')
    if parts[0] == 'toggle':
        part1 = parts[1].split(',')
        part2 = parts[3].split(',')
        a = int(part1[0])
        b = int(part1[1])
        c = int(part2[0])
        d = int(part2[1])
        toggle(a,b,c,d)
    elif parts[1] == 'on':
        part1 = parts[2].split(',')
        part2 = parts[4].split(',')
        a = int(part1[0])
        b = int(part1[1])
        c = int(part2[0])
        d = int(part2[1])
        turn_on(a, b, c, d)
    elif parts[1] == 'off':
        part1 = parts[2].split(',')
        part2 = parts[4].split(',')
        a = int(part1[0])
        b = int(part1[1])
        c = int(part2[0])
        d = int(part2[1])
        turn_off(a, b, c, d)

print(f'lit lights: {len(lit_lights)}')

lights = {}
for a in range(1000):
    for b in range(1000):
        lights[(a,b)] = 0

def true_turn_on (a,b,c,d):
    for i in range(a,c+1):
        for j in range(b,d+1):
            lights[(i,j)] = lights.get((i,j))+1

def true_turn_off (a,b,c,d):
    for i in range(a,c+1):
        for j in range(b,d+1):
            lights[(i, j)] = max(lights.get((i, j))-1,0)

def true_toggle (a,b,c,d):
    for i in range(a,c+1):
        for j in range(b,d+1):
            lights[(i,j)] = lights.get((i,j))+2

for instruction in instructions:
    parts = instruction.split(' ')
    if parts[0] == 'toggle':
        part1 = parts[1].split(',')
        part2 = parts[3].split(',')
        a = int(part1[0])
        b = int(part1[1])
        c = int(part2[0])
        d = int(part2[1])
        true_toggle(a,b,c,d)
    elif parts[1] == 'on':
        part1 = parts[2].split(',')
        part2 = parts[4].split(',')
        a = int(part1[0])
        b = int(part1[1])
        c = int(part2[0])
        d = int(part2[1])
        true_turn_on(a, b, c, d)
    elif parts[1] == 'off':
        part1 = parts[2].split(',')
        part2 = parts[4].split(',')
        a = int(part1[0])
        b = int(part1[1])
        c = int(part2[0])
        d = int(part2[1])
        true_turn_off(a, b, c, d)

brightness = sum(lights.values())

print(f'brightness: {brightness}')