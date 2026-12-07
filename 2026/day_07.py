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
from z3 import Real, SolverFor, sat


def solve(x):
	s = SolverFor("QF_LRA")
	locs = {}

	def add_loc(key):
		if key not in locs:
			locs[key] = (Real(f'{key}_x'), Real(f'{key}_y'))
		return locs[key]

	for line in x:
		parts = line.split()
		coords = aoc.ints(line)
		kx, ky = add_loc(parts[0])

		if parts[2] == "at":
			s.add(kx == coords[0], ky == coords[1])
		elif parts[-2] == "from":
			fx, fy = add_loc(parts[-1])
			s.add(kx == fx + coords[0], ky == fy + coords[1])
		elif parts[2] == "between":
			ax, ay = add_loc(parts[-3])
			bx, by = add_loc(parts[-1])
			s.add(2 * kx == ax + bx, 2 * ky == ay + by)

	if s.check() == sat:
		m = s.model()
		sx, sy = locs["SHOVEL"]
		p1 = f'{m.eval(sx, model_completion=True)},{m.eval(sy, model_completion=True)}'
		
		xx, xy = locs["X"]
		p2 = f'{m.eval(xx, model_completion=True)},{m.eval(xy, model_completion=True)}'

		return p1, p2


data = aoc.collect_input("input.txt")
#data = aoc.collect_input("test_input.txt")

data = list(map(str, data.split('\n')))

start = timer()

# Part 1
ans1, ans2 = solve(data if type(data) == str else data.copy())
print(ans1)
if ans1 != "Part 1 Empty": pyperclip.copy(ans1)

# Part 2
#ans2 = part2(data if type(data) == str else data.copy())
print(ans2)
if ans2 != "Part 2 Empty": pyperclip.copy(ans2)

end = timer()
print("\nTime elapsed: {:.3}s".format(end - start))
