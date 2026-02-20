with open('input/day_02.txt', 'r') as file_object:
    present = file_object.read()
present_dimensions = present.splitlines()
total_wrapping_paper = 0
total_ribbon = 0
for dimension in present_dimensions:
    present_dimension = dimension.split('x')
    l = int(present_dimension[0])
    w = int(present_dimension[1])
    h = int(present_dimension[2])
    surface_area = 2*l*w + 2*w*h + 2*h*l
    extra = min(l*w, w*h, h*l)
    total_wrapping_paper += surface_area + extra
    ribbon1 = 2*min(l+w, w+h, h+l)
    ribbon2 = l*w*h
    total_ribbon += ribbon1 + ribbon2
print(f'square feet of wrapping paper: {total_wrapping_paper}; total feet of ribbon: {total_ribbon}')
