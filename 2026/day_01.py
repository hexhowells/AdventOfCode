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
	c = Counter(x)
	m = c.most_common(3)
	return m[0][0] * m[1][0] * m[2][0]


def part2(x):
	c = Counter(x)
	m = c.most_common()[-3:]
	return m[0][0] * m[1][0] * m[2][0]


data = aoc.collect_input("input.txt")
#data = aoc.collect_input("test_input.txt")

data = list(map(int, data.split('\n')))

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