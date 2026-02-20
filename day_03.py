with open('input/day_03.txt', 'r') as file_object:
    instructions = file_object.read()
south_north = 0
east_west = 0
location = (south_north, east_west)
present_locations = {location}
for i in instructions:
    if i == '^':
        south_north += 1
    elif i == 'v':
        south_north -= 1
    elif i == '>':
        east_west += 1
    elif i == '<':
        east_west -= 1
    location = (south_north, east_west)
    present_locations.add(location)
print(f'Houses receiving at least one present : {len(present_locations)}')

south_north_s = 0
south_north_r = 0
east_west_s = 0
east_west_r = 0
location_s = (south_north_s, east_west_s)
location_r = (south_north_r, east_west_r)
present_locations = {location_s, location_r}
turn = 0
for i in instructions:
    turn += 1
    if turn % 2 == 1:
        if i == '^':
            south_north_s += 1
        elif i == 'v':
            south_north_s -= 1
        elif i == '>':
            east_west_s += 1
        elif i == '<':
            east_west_s -= 1
        location_s = (south_north_s, east_west_s)
        present_locations.add(location_s)
    else:
        if i == '^':
            south_north_r += 1
        elif i == 'v':
            south_north_r -= 1
        elif i == '>':
            east_west_r += 1
        elif i == '<':
            east_west_r -= 1
        location_r = (south_north_r, east_west_r)
        present_locations.add(location_r)
print(f'Houses receiving at least one present with robot: {len(present_locations)}')
