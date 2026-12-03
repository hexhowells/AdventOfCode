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
	grid = aoc.Grid(x)
	ans = 0

	for row in range(grid.h-1):
		for col in range(grid.w-1):
			if grid.get((row, col)) != '#':
				continue

			max_c = min(grid.w, col+(grid.h-row))
			for c in range(col+1, max_c):
				if grid.get((row, c)) == '#':
					d = c - col
					if (row+d) >= grid.h:
						continue
					if grid.get((row+d, col)) == '#' and grid.get((row+d, c)) == '#':
						ans += 1

	return ans


def part2(x):
	grid = aoc.Grid(x)
	ans = 0

	for row in range(grid.h-1):
		for col in range(grid.w-1):
			if grid.get((row, col)) != '#':
				continue

			for r in range(row, grid.h-1):
				for c in range(col+1, grid.w):
					if grid.get((r, c)) == '#':
						d_c = c - col
						d_r = r - row
						
						if (r+d_c) >= grid.h or (row+d_c) >= grid.h or (col-d_r) < 0 or (c-d_r) < 0:
							continue

						if grid.get((row+d_c, col-d_r)) == '#' and grid.get((r+d_c, c-d_r)) == '#':
							ans += 1

	return ans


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