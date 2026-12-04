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


def valid(line, s):
	cols = [None]*s
	
	for i in range(0, len(line), s):
		seq = line[i:i + s]
		
		for i in range(len(seq)):
			if seq[i] != '?' and cols[i] == None:
				cols[i] = seq[i]
			elif seq[i] != '?' and cols[i] != seq[i]:
				return False
	
	return True


def part1(x):
	#return sum(next((s for s in range(1, len(line) + 1) if valid(line, s)), 0) for line in x)
	ans = 0

	for line in x:
		for s in range(1, len(line)+1):
			if valid(line, s):
				ans += s
				break

	return ans
				

def part2(x):
	line = ''.join(x)
	#return next((s for s in range(1, len(line)+1) if valid(line, s)), 0)
	for s in range(1, len(line)+1):
		if valid(line, s):
			return s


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