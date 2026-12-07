from collections import *
import math
#import numpy as np
from timeit import default_timer as timer
import itertools
from functools import cache
import heapq
from tqdm import tqdm
import pyperclip
import aoc


def part1(x):
	grid = defaultdict(set)
	for line in x:
		nums = aoc.ints(line, neg=False)
		for n in nums[1:]:
			grid[nums[0]].add(n)
			grid[n].add(nums[0])

	edge_dist = {}
	q = deque([])

	edges = [(edge, n) for edge, n in grid.items() if len(n) < 4]

	for edge, _ in edges:
		edge_dist[edge] = 0

	for _, nbrs in edges:
		q.extend([n for n in nbrs if n not in edge_dist])

	while q:
		light = q.popleft()
		edge_dist[light] = min([edge_dist.get(d, 100)+1 for d in grid[light]])
		q.extend([n for n in grid[light] if n not in edge_dist])

	return max(edge_dist, key=edge_dist.get)  # type: ignore
			

def part2(x):
	lights = defaultdict(set)
	for line in x:
		nums = aoc.ints(line, neg=False)
		for n in nums[1:]:
			lights[nums[0]].add(n)
			lights[n].add(nums[0])

	grid = aoc.Grid(aoc.gen_grid(41, 41, -1))
	placed = set()

	# place corner
	corner = next(u for u, nbrs in lights.items() if len(nbrs) == 2)
	a, b = lights[corner]
	grid.set((0, 0), corner)
	grid.set((0, 1), a)
	grid.set((1, 0), b)
	placed.update((corner, a, b))

	# fill top row
	for c in range(2, 41):
		prev = grid.get((0, c-1))
		nxt = next(u for u in lights[prev] if u not in placed and len(lights[u]) <= 3)
		grid.set((0, c), nxt)
		placed.add(nxt)

	# fill other rows
	for r in range(1, 41):
		if r > 1:
			prev = grid.get((r - 1, 0))
			nxt = next(u for u in lights[prev] if u not in placed)
			grid.set((r, 0), nxt)
			placed.add(nxt)

		for c in range(1, 41):
			top = grid.get((r - 1, c))
			left = grid.get((r, c - 1))
			nxt = ((lights[top] & lights[left]) - placed).pop()
			grid.set((r, c), nxt)
			placed.add(nxt)

	# check orientations
	anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

	for _ in range(2):
		for _ in range(4):
			offsets = set()
			for light_id, (tr, tc) in anchors.items():
				r, c = grid.find(light_id)[0]
				offsets.add((tr - r, tc - c))

			if len(offsets) == 1:
				dr, dc = offsets.pop()
				r, c = grid.find(2026)[0]
				return f"{r + dr},{c + dc}"

			grid.rotate_90()
		grid.transpose()
	
	return -1


data = aoc.collect_input("input.txt")
#data = aoc.collect_input("test_input.txt")

data = list(map(str, data.split('\n')))

start = timer()

# Part 1
ans1 = part1(data if type(data) == str else data.copy())
print(ans1)
if ans1 != "Part 1 Empty": pyperclip.copy(ans1)

# Part 2
ans2 = part2(data if type(data) == str else data.copy())
print(ans2)
if ans2 != "Part 2 Empty": pyperclip.copy(ans2)

end = timer()
print("\nTime elapsed: {:.3}s".format(end - start))