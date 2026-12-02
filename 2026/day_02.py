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
	c = {'r':1, 'o':2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
	x = ['r'] + x

	return sum([(c[b] - c[a]) % 6 if b != a else 6 for a, b in zip(x, x[1:])])


def part2(x):
	c = Counter(x)
	u = len(c) - 1
	return ((len(x)-u)*6) + (u-1)*5 + 4


data = aoc.collect_input("input.txt")
#data = aoc.collect_input("test_input.txt")

data = list(data)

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