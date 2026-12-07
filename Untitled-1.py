start = 0

def check_length(curr_display, new_display):
    if len(list(str(new_display))) > 4:
        return curr_display
    return new_display

new_start = str(start) + '9'
start = check_length(start, int(new_start))

print(start)