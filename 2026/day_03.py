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


def solve(x):
	grid = aoc.Grid(x)
	ans1, ans2 = 0, 0
	points = grid.find('#')

	for i in range(len(points)):
		p1 = points[i]
		for j in range(i+1, len(points)):
			p2 = points[j]
			if p2[0] >= p1[0] and p2[1] > p1[1]:
				dr = p2[0] - p1[0]
				dc = p2[1] - p1[1]
				p3 = (p1[0]+dc, p1[1]-dr)
				p4 = (p2[0]+dc, p2[1]-dr)
				if grid.valid(*p3) and grid.get(p3) == '#' and grid.valid(*p4) and grid.get(p4) == '#':
					ans2 += 1
					if p2[0] == p1[0]:
						ans1 += 1

	return ans1, ans2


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