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
import re


btn_pattern = re.compile(
		r"(?P<num>\[\d\])|"
		r"(?P<div>\[/\d\])|"
		r"(?P<mul>\[\*\d\])|"
		r"(?P<rep>\[\d->\d\])|"
		r"(?P<bsp>\[bksp\])|"
		r"(?P<oct>\[oct\])|"
	)


def push_btn(s, b):
	m = btn_pattern.fullmatch(b)

	match m.lastgroup:
		case "num":
			s = b[1] if s == '0' else s+b[1]
		case "div":
			s = str(int( int(s) / int(b[2]) ))
		case "mul":
			s = str(int(s) * int(b[2]))
		case "rep":
			s = s.replace(b[1], b[4])
		case "bsp":
			s = '0' if len(s) == 1 else s[:-1]
		case "oct":
			s = oct(int(s))[2:]

	return s


def part1(x):
	seen = set()
	q = deque([('0', 1)])

	while q:
		state, d = q.popleft()
		for btn in x:
			s2 = push_btn(state, btn)
			seen.add(s2)
			
			if d < 3:
				q.append((s2, d+1))

	return sum([int(a) for a in seen])


def part2(x):
	seen = set()
	q = deque(['0'])

	while q:
		state = q.popleft()
		for btn in x:
			s2 = push_btn(state, btn)
			
			if len(s2) <= 4 and s2 not in seen:
				seen.add(s2)
				q.append(s2)

	return sum([int(a) for a in seen])


data = aoc.collect_input("input.txt")
#data = aoc.collect_input("test_input.txt")

data = list(map(str, data.split(' ')))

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