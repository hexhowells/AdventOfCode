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
	acc = 2026
	for line in x:
		line = line.split("= ")[1]
		if "if" in line:
			line += " else acc"
		acc = eval(line)

	return acc


def parse_line(line):
	parts = line.split(' ')
	op = parts[3]
	comp, comp_num = (parts[7], int(parts[8])) if len(parts) > 5 else (None, None)
	num = int(parts[4]) if parts[2] == "acc" else int(parts[2])

	return op, num, comp, comp_num


def merge_intervals(targets):
	targets.sort()
	merged = [targets[0]]
	
	for lo, hi in targets[1:]:
		prev_lo, prev_hi = merged[-1]
		if lo <= prev_hi + 1:
			merged[-1] = (prev_lo, max(prev_hi, hi))
		else:
			merged.append((lo, hi))
	
	return merged


def part2(x):
	targets = [(2026, 2026)]

	for line in reversed(x):
		op, num, comp, comp_num = parse_line(line)
		new_targets = []

		for lo, hi in targets:
			# clip intervals if they dont meet the constraint
			if comp == "<":
				if (n_lo := max(lo, comp_num)) <= hi:
					new_targets.append((n_lo, hi))
			elif comp == ">":
				if lo <= (n_hi := min(hi, comp_num)):
					new_targets.append((lo, n_hi))

			# algebra
			p_lo, p_hi = (lo - num, hi - num) if op == "+" else (num - hi, num - lo)

			# clip results from algebra
			if comp == "<":
				p_hi = min(p_hi, comp_num - 1)
			elif comp == ">":
				p_lo = max(p_lo, comp_num + 1)

			if p_lo <= p_hi:
				new_targets.append((p_lo, p_hi))
	
		targets = merge_intervals(new_targets)

	return sum([t[1] - t[0] + 1 for t in targets])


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