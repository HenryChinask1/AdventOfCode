
map_coords = {}
data = open('Advent of Code Inputs/2026day7TEST.txt').read().split('\n')

for row in data:
    direction = [i for i in row.split(' ')]
    map_coords[direction[0]] = direction[2:]

print(map_coords)