from itertools import product, chain

buttons = ['/2', '0->1', '1->9', 'bksp', '*5', '2', '9', '*8', 'oct']
test_buttons = ['9', '*9', '/2', '1->9', 'oct', 'bksp']

def process_option(option):
    start = 0
    for i in option:
        if '/' in i:
            start = start // int(i[1:])
        elif '->' in i:
            new_start = list(str(start))
            for idx in range(len(new_start)):
                if new_start[idx] == i[0]:
                    new_start[idx] = i[3:]
            start = int(''.join(new_start))
        elif i == 'bksp':
            if len(list(str(start))) == 1:
                start = 0
            else:
                new_start = str(start)
                start = int(''.join(new_start[0:len(new_start) - 1]))
        elif '*' in i:
            start *= int(i[1:])
        elif i == 'oct':
            new_start = f'{start:o}'
            start = int(new_start)
        else:
            if start == 0:
                start = int(i)
            else:
                new_start = str(start) + i
                start = int(new_start)
    return start

def check_length(curr_display, new_display):
    if len(list(str(new_display))) > 4:
        return curr_display
    return new_display

def two_process_option(option):
    start = 0
    for i in option:
        if '/' in i:
            new_start = start // int(i[1:])
            start = check_length(start, new_start)
        elif '->' in i:
            new_start = list(str(start))
            for idx in range(len(new_start)):
                if new_start[idx] == i[0]:
                    new_start[idx] = i[3:]
            start = check_length(start, int(''.join(new_start)))
        elif i == 'bksp':
            if len(list(str(start))) == 1:
                start = 0
            else:
                new_start = str(start)
                start = check_length(start, int(''.join(new_start[0:len(new_start) - 1])))
        elif '*' in i:
            new_start = start * int(i[1:])
            start = check_length(start, new_start)
        elif i == 'oct':
            new_start = f'{start:o}'
            start = check_length(start, int(new_start))
        else:
            if start == 0:
                start = int(i)
            else:
                new_start = str(start) + i
                start = check_length(start, int(new_start))
    return start

button_options =  chain.from_iterable(product(buttons, repeat=n) for n in [1, 2, 3])
total_sum = set()
for option in button_options:
    reachable_value = process_option(option)
    total_sum.add(reachable_value)
print(f'Part One: {sum(total_sum)}')

two_button_options = []
for length in range(1, len(buttons) + 1):
    two_button_options.extend(product(buttons, repeat=length))
two_total_sum = set()
for option in two_button_options:
    reachable_value = two_process_option(option)
    two_total_sum.add(reachable_value)
print(f'Part Two: {sum(two_total_sum)}')