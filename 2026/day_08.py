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
	pwd = x[0].split(' ')[1]
	start = aoc.ints(x[1])[0]
	length = aoc.ints(x[2])[0]

	i = 1

	while len(pwd) < start+length:
		sub = pwd[i-1:i+i-1]
		pwd += sub[::-1]
		i += 1

	return pwd[start-1:start+length-1]


def part2(x):
	pwd = x[0].split(' ')[1]
	start = aoc.ints(x[1])[0] + 100000000000000
	length = aoc.ints(x[2])[0]

	def get_char(i):
		while i >= len(pwd):
			appnd = i - len(pwd)
			n = (math.isqrt(8 * appnd + 1) + 1) // 2
			prev_tri = n * (n - 1) // 2
			offset = appnd - prev_tri
			i = ((2 * n) - 2 - offset)
			print(appnd, n, prev_tri, offset, i)
		
		return pwd[i]

	return ''.join([get_char(i) for i in range(start - 1, start + length - 1)])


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