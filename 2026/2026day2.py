from collections import Counter

def partOne():
    robot_program: str = open('Advent of Code Inputs/2026day2.txt').read()
    rainbow = {'r': 'roygbv', 'o': 'oygbvr', 'y': 'ygbvro', 'g': 'gbvroy', 'b': 'bvroyg', 'v': 'vroygb'}
    count = 0
    prev = 'r'

    for idx, move in enumerate(robot_program):
        if idx == 0:
            continue
        for i, seq in enumerate(rainbow[prev]):
            #print(f'idx={idx}, move={move}, i={i}, seq={seq}, count={count}, prev={prev}')
            if seq == move:
                if i == 0:
                    count += 6
                else:
                    count += i
                prev = move
                break
    return count

def partTwo():
    robot_program = open('Advent of Code Inputs/2026day2b.txt').read()
    counts = Counter(robot_program)
    count = (6 * counts['r']) + 5 + (6 * (counts['v'] - 1)) + 4 + (6 * (counts['g'] - 1)) + 5 + (6 * (counts['y'] - 1)) + 5 + (6 * (counts['o'] - 1))
    return count


print(f'Part One: {partOne()}')
print(f'Part Two: {partTwo()}')