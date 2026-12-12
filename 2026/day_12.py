from collections import deque
from timeit import default_timer as timer
import heapq
import pyperclip
import aoc

move = {'U': (-1, 0), 'D': (1, 0), 'R': (0, 1), 'L': (0, -1)}
opposite = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
sides = {'L': (9, 0),'R': (9, 18),'U': (0, 9),'D': (18, 9)}


def BFS(grid, start, end):
	seen = {start}
	q = deque([(start, 1)])

	while q:
		node, dist = q.popleft()
		if node == end:
			return dist

		for n in grid.get_neighbour_coords(node):
			if n not in seen and grid.get(n) != '#':
				seen.add(n)
				q.append((n, dist + 1))

	return 0


def build_room_maps(grid, n):
	pairs = [('L', 'U'), ('L', 'R'), ('L', 'D'), ('D', 'R'), ('U', 'R'), ('D', 'U')]
	d = {}

	for entry, exit_ in pairs:
		if (cell_count := BFS(grid, sides[entry], sides[exit_])) > 0:
			d[(entry, exit_)] = cell_count
			d[(exit_, entry)] = cell_count

	return d


def dijkstra(grid, start_side, paths, sides, n):
	start_state = (*sides[start_side], start_side)
	distances = {start_state: 0}
	pq = [(0, start_state)]
	exit_dists = {}

	while pq:
		curr_dist, (r, c, entry_side) = heapq.heappop(pq)

		if curr_dist > distances[(r, c, entry_side)]:
			continue

		sub_paths = paths.get(grid.get((r, c)), {})

		for exit_side, (dr, dc) in move.items():
			if (entry_side, exit_side) not in sub_paths:
				continue

			new_dist = curr_dist + sub_paths[(entry_side, exit_side)]

			if (r, c) == sides[exit_side]:
				if exit_side != start_side and new_dist < exit_dists.get(exit_side, float('inf')):
					exit_dists[exit_side] = new_dist
				continue

			nr, nc = r + dr, c + dc
			if 0 <= nr < n and 0 <= nc < n:
				next_state = (nr, nc, opposite[exit_side])
				if new_dist < distances.get(next_state, float('inf')):
					distances[next_state] = new_dist
					heapq.heappush(pq, (new_dist, next_state))

	return exit_dists


def contract_all(room_maps, room_paths, n):
	next_paths = {}

	for room, grid in room_maps.items():
		d = {}
		for start_side in ('L', 'R', 'U', 'D'):
			for exit_side, dist in dijkstra(grid, start_side, room_paths, sides, n).items():
				d[(start_side, exit_side)] = dist
		next_paths[room] = d

	return next_paths


def part1(x):
	room_paths = {}
	room_maps = {}
	rec_size = 0

	for block in x:
		header, rec, mundane = block.strip().split("\n\n")
		room = header[6]

		rec_lines = rec.split("\n")
		rec_size = len(rec_lines)

		mundane_grid = aoc.Grid(mundane.split("\n"))
		room_paths[room] = build_room_maps(mundane_grid, mundane_grid.h)
		room_maps[room] = aoc.Grid(rec_lines)
	
	for _ in range(9):
		room_paths = contract_all(room_maps, room_paths, rec_size)

	return room_paths['T'][('L', 'R')] - 1


def part2(x):
	return "Merry Christmas!"


data = aoc.collect_input("input.txt")
#data = aoc.collect_input("test_input.txt")

data = list(map(str, data.strip().split('\n\n\n')))

start = timer()

# Part 1
ans1 = part1(data if type(data) == str else data.copy())
print(ans1)
if ans1 != "Part 1 Empty":
	pyperclip.copy(ans1)

# Part 2
ans2 = part2(data if type(data) == str else data.copy())
print(ans2)
if ans2 != "Part 2 Empty":
	pyperclip.copy(ans2)

end = timer()
print("\nTime elapsed: {:.3}s".format(end - start))