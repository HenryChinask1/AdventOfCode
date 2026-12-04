from itertools import combinations

def partOne():
    puzzleInput = open('Advent of Code Inputs/2026day3.txt').read().split('\n')
    forest = []
    for i in puzzleInput:
        row = list(i)
        forest.append(row)

    grid_points = {'#': []}
    for row in range(len(forest)):
        for col in range(len(forest)):
            if forest[row][col] == '#':
                grid_points['#'].append((row, col))

    squares = set()
    for (x1, y1), (x2, y2) in combinations(grid_points['#'], 2):
        dx = abs(x1 - x2)
        dy = abs(y1 - y2)
        if dx == dy and dx > 0:
            p3 = (x1, y2)
            p4 = (x2, y1)
            if p3 in grid_points['#'] and p4 in grid_points['#']:
                square = tuple(sorted([(x1, y1), (x2, y2), p3, p4]))
                squares.add(square)
    print(f'Part One: {len(squares)}')

def partTwo():
    puzzleInput = open('Advent of Code Inputs/2026day3.txt').read().split('\n')
    forest = []
    for i in puzzleInput:
        row = list(i)
        forest.append(row)

    grid_points = {'#': []}
    for row in range(len(forest)):
        for col in range(len(forest)):
            if forest[row][col] == '#':
                grid_points['#'].append((row, col))

    squares = set()
    for (x1, y1), (x2, y2) in combinations(grid_points['#'], 2):
        dx = x2 - x1
        dy = y2 - y1
        p3 = (x1 - dy, y1 + dx)
        p4 = (x2 - dy, y2 + dx)
        if p3 in grid_points['#'] and p4 in grid_points['#']:
            square = tuple(sorted([(x1, y1), (x2, y2), p3, p4]))
            squares.add(square)

        p3_alt = (x1 + dy, y1 - dx)
        p4_alt = (x2 + dy, y2 - dx)
        if p3_alt in grid_points['#'] and p4_alt in grid_points['#']:
            square = tuple(sorted([(x1, y1), (x2, y2), p3_alt, p4_alt]))
            squares.add(square)

    print(f'Part Two: {len(squares)}')

partOne()
partTwo()