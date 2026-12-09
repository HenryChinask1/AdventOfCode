from collections import deque
import re

data = open('Advent of Code Inputs/2026day6TEST.txt').read().split('\n')

lights = {}
full_light_map = {}
dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
start = (0, 0)

for light_detail in data:
    main_light = re.findall(r'\d+', light_detail)
    light_key = int(main_light[0])
    light_val = set(int(i) for i in main_light[1:])
    lights[light_key] = light_val

for key, val in lights.items():
    full_light_map[key] = set(val)

for key, val in lights.items():
    for light in val:
        try:
            full_light_map[light].add(key)
        except KeyError:
            full_light_map[light] = {key}

corners = [key for key in full_light_map if len(full_light_map[key]) == 2]
    
print(corners)