from collections import deque
import re

data = open('Advent of Code Inputs/2026day6TEST.txt').read().split('\n')

def make_light_map(data):

    lights = {}
    full_light_map = {}

    for light_detail in data:
        main_light = re.findall(r'\d+', light_detail)
        light_key = main_light[0]
        light_val = set(i for i in main_light[1:])
        lights[light_key] = light_val

    for key, val in lights.items():
        full_light_map[key] = set(val)

    for key, val in lights.items():
        for light in val:
            try:
                full_light_map[light].add(key)
            except KeyError:
                full_light_map[light] = {key}
    return full_light_map

def check_for_space(partial_map, coord):
    if coord in partial_map:
        return partial_map[coord]
    return

full_light_map = make_light_map(data)
corners = [key for key in full_light_map if len(full_light_map[key]) == 2]


queue = deque(full_light_map)
dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
start: tuple[int, int] = (0, 0)
# {(0, 0): '7', (0, 1): '5', (1, 0): '8'}
positioned_map: dict[tuple[int, int], str] = {start: corners[0]}
visited = {i: [] for i in queue}

while queue:
    point = queue.popleft() #full_light_map dict key
    #'7'
    visited[point].append(start)

    if len(full_light_map[point]) == 2:
        pass
        # process two nodes, one down, one right
    elif len(full_light_map[point]) == 3:
        pass
        # process three nodes: put the other two down and right
    elif len(full_light_map[point]) == 4:
        pass
        #put one node on each side
    for neighbor in full_light_map[point]:
        #'8', then '5'
        # first, check if 8 is in visited. if not, and the curr_light is a corner
        if neighbor in visited:
            start = visited[curr_light]
            coords = [(start[0], start[1] + 1), (start[0] + 1, start[1]), (start[0], start[1] - 1), (start[0] - 1, start[1])]
            assert visited[neighbor] in coords
        
            for dir in dirs:
                dx = start[0] + dir[0]
                dy = start[1] + dir[1]
                check_neightbor = check_for_space(positioned_map, coord=(dx, dy))
                if not check_neightbor and (dx, dy) not in visited:
                    positioned_map[(dx, dy)] = neighbor
                    visited[neighbor] = (dx, dy)
                    start = (dx, dy)
                    break
        else:
            queue.append(point)

                
    #print(f'{point=}\n{positioned_map=}\n{visited=}')