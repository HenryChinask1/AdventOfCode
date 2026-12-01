input: list[str]= open('Advent of Code Inputs/2015day7TEST.txt').read().split('\n')
puzzleInput: list[list[str]] = []
for i in input:
    puzzleInput.append(i.split(' '))

MASK: int = 0xFFFF

def build_ans_key(puzzle: list[list[str]]) -> dict:
    ans: dict[str, list[str]] = {}
    for line in puzzle:
        ans[line[-1]] = line[0:len(line) - 2]
    return ans

def check_wire_a(wires):
    if wires['a'] != -1:
        print(f"Part One: {wires['a']}")

def dfs(ans_key, node, visited=None):
    if visited == None:
        visited = {i: -1 for i in ans_key}
    check_wire_a(visited)

    for neighbor in ans_key.get(node):
        if visited[neighbor] == -1:

            dfs(ans_key, neighbor, visited)
    return visited

ans: dict[str, list[str|int]] = build_ans_key(puzzleInput)
for k, v in ans.items():
    for idx, val in enumerate(v):
        if str(val).isdigit():
            ans[k][idx] = int(ans[k][idx])

# OK: ans is like these:
# 123 -> x
# 456 -> y
# x AND y -> d
# x OR y -> e
# x LSHIFT 2 -> f
# y RSHIFT 2 -> g
# NOT x -> h
# NOT y -> i

# First item in dict, check the first item in the list,
# if it's a number, leave it
# if its and operand, leave it
# if it's a letter, move to that letter of the dictionary and start checking the list
# if it's a number, leave it
# if it's an operand, leave it
# if it's a letter, move to that letter of the dictionary and start checking
# if it's the last item of the list and it's a number, process the list into one number
# if the length of the list is one and it's a number, skip it
# seen & processed: add this letter to a set and when the set has all of the 


dfs(ans, 'd', visited=None)

print(f'Part One: {ans['d']}')