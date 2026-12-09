from collections import deque
import re

data = open('Advent of Code Inputs/2026day6TEST.txt').read().split('\n')

lights = {}

for light_detail in data:
    main_light = re.findall(r'\d+', light_detail)
    lights[int(main_light[0])] = [int(i) for i in main_light[1:]]


def bfs(lights, start):
    visited = []
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            visited.append(node)
            for neighbor in lights[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

tree = bfs(lights, start=7)
print(tree)