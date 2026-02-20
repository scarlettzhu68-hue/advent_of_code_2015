with open('input/day_05.txt', 'r') as file_object:
    input_string = file_object.read()
input_string = input_string.splitlines()
def nice(string):
    vowels = ['a', 'e', 'i', 'o', 'u']
    vowel_count = 0
    for i in string:
        if i in vowels:
            vowel_count += 1
        else:
            vowel_count = vowel_count

    if vowel_count < 3:
        return 0

    double_char = 0
    for i in range (0, len(string)-1):
        if string[i] == string[i+1]:
            double_char = 1
            break
    if double_char == 0:
        return 0

    bad_string = ['ab', 'cd', 'pq', 'xy']
    for i in bad_string:
        if i in string:
            return 0

    return 1

nice_count = 0
for string in input_string:
    nice_count += nice(string)

print(f'nice strings: {nice_count}')

def new_nice(string):
    two_letter_list = []
    for i in range(0, len(string)-1):
        two_letter_list.append(string[i]+string[i+1])
    if len(two_letter_list) == len(set(two_letter_list)):
        return 0
    else:
        Non_consecutive_repetition = 0
        for i in range(0, len(two_letter_list)-1):
            if two_letter_list[i] in two_letter_list[i+2:]:
                Non_consecutive_repetition = 1
                break
        if Non_consecutive_repetition == 0:
            return 0

    xyx = 0
    for i in range(0, len(string) - 2):
        if string[i] == string[i+2]:
            xyx =1
            break
    if xyx == 0:
        return 0
    else:
        return 1

new_nice_count = 0
for string in input_string:
    new_nice_count += new_nice(string)

print(f'new nice strings: {new_nice_count}')




