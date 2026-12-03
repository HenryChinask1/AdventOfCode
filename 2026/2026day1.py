from collections import Counter

def partOne():
    res = [int(item) for item, count in Counter(open('Advent of Code Inputs/2026day1.txt').read().split('\n')).most_common(3)]
    print(f"Part One: {res[0] * res[1] * res[2]}")
    return

def partTwo():
    res = [int(item) for item, count in Counter(open('Advent of Code Inputs/2026day1.txt').read().split('\n')).most_common()[:-3 - 1: -1]]
    print(f"Part Two: {res[0] * res[1] * res[2]}")
    return

def bothParts():
    res = ([int(item) for item, count in Counter(open('Advent of Code Inputs/2026day1.txt').read().split('\n')).most_common(3)],
           [int(item) for item, count in Counter(open('Advent of Code Inputs/2026day1.txt').read().split('\n')).most_common()[:-3 - 1: -1]])
    print(f'Part One: {res[0][0] * res[0][1] * res[0][2]}')
    print(f'Part Two: {res[1][0] * res[1][1] * res[1][2]}')
    return

partOne()
partTwo()
bothParts()