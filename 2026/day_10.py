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
from bitarray import bitarray
import sys
sys.setrecursionlimit(10000)


costs = {
	'.': 0,
	'#': 0,
	'|': 2,
	'-': 3,
	'F': 5,
	'7': 7,
	'L': 11,
	'J': 13,
}

def compute_cost(grid):
	cost = 0
	for (r, c) in grid.all_points():
		cost += costs[grid.get((r, c))] * (1 + r + (c*1000))
	return cost

# 111111 <- 1 bit for each component
# if # above, then it rules out certain components
# so xor with bitarray 111111 (+) 101100 = 010011
# continue for all neighbours, then if there is a single bit remaining, you know the component

def fill_known_components(grid):
	q = deque(grid.find('.'))
	
	tile_map = {
		'ww..': '-',
		'..ww': '|',
		'w.w.': 'J',
		'w..w': '7',
		'.ww.': 'L',
		'.w.w': 'F',
		'..##': '-',
		'##..': '|',
		'.#.#': 'J',
		'.##.': '7',
		'#..#': 'L',
		'#.#.': 'F',
	}

	cons = [{'L', 'F', '-'}, {'J', '7', '-'}, {'7', 'F', '|'}, {'J', 'L', '|'}]


	while q:
		(r, c) = q.popleft()
		if grid.get((r, c)) != '.': 
			continue

		neighbour_cells = [(r, c-1), (r, c+1), (r-1, c), (r+1, c)]
		n_tiles = ''
		con_count = 0
		blk_count = 0

		for i, n in enumerate(neighbour_cells):
			if not grid.valid(*n):
				blk_count += 1
				n_tiles += '#'
				continue

			tile_val = grid.get(n)

			if tile_val in cons[i]:
				con_count += 1
				n_tiles += 'w'
			elif tile_val == '#' or (tile_val != '.' and tile_val not in cons[i]):
				blk_count += 1
				n_tiles += '#'
			else:
				n_tiles += '.'

		if con_count == 2:
			n_tiles = n_tiles.replace('#', '.')
			grid.set((r, c), tile_map[n_tiles])
		elif blk_count == 2:
			n_tiles = n_tiles.replace('w', '.')
			grid.set((r, c), tile_map[n_tiles])
		else:
			continue

		for n in neighbour_cells:
			if grid.valid(*n) and grid.get(n) == '.':
				q.append(n)

	return grid


def part1(x):
	grid = aoc.Grid(x)

	grid = fill_known_components(grid)

	return compute_cost(grid)


comp_tiles = ['|', '-', 'F', '7', 'L', 'J']
cons = [{'L', 'F', '-'}, {'J', '7', '-'}, {'7', 'F', '|'}, {'J', 'L', '|'}]
wires = [bitarray('010101'), bitarray('011010'), bitarray('100011'), bitarray('101100')]
blocks = [bitarray('101010'), bitarray('100101'), bitarray('011100'), bitarray('010011')]

def candidates(grid, p):
	(r, c) = p
	comps = bitarray('111111') # | - F 7 L J

	for i, n in enumerate([(r, c-1), (r, c+1), (r-1, c), (r+1, c)]):
		if grid.valid(*n):
			tile = grid.get(n)
			if tile in cons[i]:
				comps &= wires[i]
			elif tile != '.':
				comps &= blocks[i]
		else:
			comps &= blocks[i]

	for i in range(6):
		if comps[i] == 1:
			yield comp_tiles[i]


# def possible(grid, p, candidate):
# 	(r, c) = p

# 	left_open = grid.valid(r, c-1) and grid.get((r, c-1)) in {'.', 'L', 'F', '-'}
# 	left_blk = not grid.valid(r, c-1) or grid.get((r, c-1)) in {'.', '#', 'J', '7', '|'}

# 	right_open = grid.valid(r, c+1) and grid.get((r, c+1)) in {'.', 'J', '7', '-'}
# 	right_blk = not grid.valid(r, c+1) or grid.get((r, c+1)) in {'.', '#', 'L', 'F', '|'}

# 	up_open = grid.valid(r-1, c) and grid.get((r-1, c)) in {'.', '7', 'F', '|'}
# 	up_blk = not grid.valid(r-1, c) or grid.get((r-1, c)) in {'.', '#', 'L', 'J', '-'}

# 	down_open = grid.valid(r+1, c) and grid.get((r+1, c)) in {'.', 'L', 'J', '|'}
# 	down_blk = not grid.valid(r+1, c) or grid.get((r+1, c)) in {'.', '#', '7', 'F', '-'}

# 	match candidate:
# 		case '|':
# 			return up_open and down_open and left_blk and right_blk
# 		case '-':
# 			return left_open and right_open and up_blk and down_blk
# 		case 'F':
# 			return down_open and right_open and up_blk and left_blk
# 		case '7':
# 			return down_open and left_open and up_blk and right_blk
# 		case 'L':
# 			return up_open and right_open and down_blk and left_blk
# 		case 'J':
# 			return up_open and left_open and down_blk and right_blk


def next_to_check(grid, p, prev, start):
	curr = p
	steps = 0

	while True:
		r, c = curr
		match grid.get(curr):
			case '|': neighbours = ((r-1, c), (r+1, c))
			case '-': neighbours = ((r, c-1), (r, c+1))
			case 'F': neighbours = ((r, c+1), (r+1, c))
			case '7': neighbours = ((r, c-1), (r+1, c))
			case 'L': neighbours = ((r-1, c), (r, c+1))
			case 'J': neighbours = ((r-1, c), (r, c-1))
			case _:   return None, None, steps

		nxt = neighbours[0] if neighbours[0] != prev else neighbours[1]
		steps += 1

		if not grid.valid(*nxt) or grid.get(nxt) == '#':
			return None, None, steps
		if nxt == start or grid.get(nxt) == '.':
			return nxt, curr, steps

		prev, curr = curr, nxt


def backtrack(grid, p, prev, start, visited, total_traces):
	np, new_prev, steps = next_to_check(grid, p, prev, start)

	if np is None:
		return False
	if np == start:
		return (visited + steps) == total_traces

	for candidate in candidates(grid, np):
		# if not possible(grid, np, candidate):
		# 	continue

		grid.set(np, candidate)
		if backtrack(grid, np, new_prev, start, visited + steps, total_traces):
			return True
		grid.set(np, '.')

	return False


def part2(x):
	grid = aoc.Grid(x)
	grid = fill_known_components(grid)
	total_traces = sum(1 for pt in grid.all_points() if grid.get(pt) != '#')
	start = next(pt for pt in grid.all_points() if grid.get(pt) not in ('.', '#'))
	backtrack(grid, start, None, start, 0, total_traces)
	print(grid)

	return compute_cost(grid)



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