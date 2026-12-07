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


def part1(x):
	locs = {}

	for _ in range(len(x)):
		for line in x:
			parts = line.split(' ')
			if parts[0] in locs:
				continue

			if "is at" in line:
				key = line.split(' ')[0]
				coords = aoc.ints(line, neg=False)
				locs[key] = ','.join([str(a) for a in coords])
			elif "from" in line:
				key = line.split(' ')[0]
				frm = line.split(' ')[-1]
				if frm not in locs: continue

				fc = [int(a) for a in locs[frm].split(',')]
				coords = aoc.ints(line)
				locs[key] = f'{fc[0]+coords[0]},{fc[1]+coords[1]}'
			elif "between" in line:
				parts = line.split(' ')
				key = parts[0]
				a = parts[-3]
				b = parts[-1]
				if a not in locs or b not in locs: continue

				ac = [int(aa) for aa in locs[a].split(',')]
				bc = [int(aa) for aa in locs[b].split(',')]
				rd = abs(ac[0] - bc[0])
				cd = abs(ac[1] - bc[1])
				cr = min(ac[0], bc[0]) + (rd//2)
				cc = min(ac[1], bc[1]) + (cd//2)
				locs[key] = f'{cr},{cc}'

	return locs['SHOVEL']


def part2(x):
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
		x, y = locs["X"]
		return f'{m.eval(x, model_completion=True)},{m.eval(y, model_completion=True)}'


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
