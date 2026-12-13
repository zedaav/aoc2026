import re
from collections import deque
from pathlib import Path

import numpy as np


def solve(input_path: Path, loc_to_find: str) -> str:
    with input_path.open() as f:
        lines = [line.strip() for line in f if line.strip()]

    # 1. Parse rules and build a dependency graph to filter out disconnected noise
    rules = {}
    adj = {}

    for line in lines:
        if m := re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", line):
            node, x, y = m.group(1), int(m.group(2)), int(m.group(3))
            rules[node] = ("at", x, y)
            adj.setdefault(node, set())
        elif m := re.match(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", line):
            node, dx, dy, ref = (
                m.group(1),
                int(m.group(2)),
                int(m.group(3)),
                m.group(4),
            )
            rules[node] = ("from", dx, dy, ref)
            adj.setdefault(node, set()).add(ref)
            adj.setdefault(ref, set()).add(node)
        elif m := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", line):
            node, ref1, ref2 = m.group(1), m.group(2), m.group(3)
            rules[node] = ("between", ref1, ref2)
            adj.setdefault(node, set()).update([ref1, ref2])
            adj.setdefault(ref1, set()).add(node)
            adj.setdefault(ref2, set()).add(node)

    # 2. Find all variables connected to location to find (ignores unanchored distractors)
    relevant = set()
    queue = deque([loc_to_find])
    while queue:
        curr = queue.popleft()
        if curr not in relevant:
            relevant.add(curr)
            queue.extend(adj.get(curr, []))

    nodes = sorted(relevant)
    idx = {name: i for i, name in enumerate(nodes)}
    n = len(nodes)

    # 3. Build linear system A * X = b_x and A * Y = b_y
    A = np.zeros((n, n))
    b_x = np.zeros(n)
    b_y = np.zeros(n)

    for row, node in enumerate(nodes):
        rule = rules[node]
        if rule[0] == "at":
            A[row, idx[node]] = 1
            b_x[row] = rule[1]
            b_y[row] = rule[2]
        elif rule[0] == "from":
            A[row, idx[node]] = 1
            A[row, idx[rule[3]]] = -1
            b_x[row] = rule[1]
            b_y[row] = rule[2]
        elif rule[0] == "between":
            A[row, idx[node]] = 2
            A[row, idx[rule[1]]] = -1
            A[row, idx[rule[2]]] = -1

    # 4. Solve the systems
    sol_x = np.linalg.solve(A, b_x)
    sol_y = np.linalg.solve(A, b_y)

    loc_to_find_i = idx[loc_to_find]
    return f"{round(sol_x[loc_to_find_i])},{round(sol_y[loc_to_find_i])}"
