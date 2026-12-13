#!/usr/bin/env python3
"""64-Maze Blitz solver: exact shortest path (4-directional) for up to 64 grid mazes.

Fast path: bidirectional BFS over a flat byte grid with integer cell ids.
Reads stdin (sample format) or /input/<id>.in files when that directory exists.
Output: one line per maze, min steps S->E or -1.
"""
import sys, os
from collections import deque

def solve_one(grid_lines, R, C):
    # Flatten to bytes; find S and E
    flat = bytearray()
    s = e = -1
    for r, line in enumerate(grid_lines):
        b = line.encode() if isinstance(line, str) else line
        if len(b) < C:
            b = b + b'#' * (C - len(b))
        base = r * C
        si = b.find(b'S'); ei = b.find(b'E')
        if si >= 0: s = base + si
        if ei >= 0: e = base + ei
        flat += b[:C]
    if s < 0 or e < 0:
        return -1
    if s == e:
        return 0
    N = R * C
    WALL = 35  # '#'
    # dist arrays: -1 unvisited; use list of int via array('i')
    from array import array
    da = array('i', [-1]) * N
    db = array('i', [-1]) * N
    da[s] = 0; db[e] = 0
    qa = deque([s]); qb = deque([e])
    Cm1 = C - 1; Rm1 = R - 1
    while qa and qb:
        # expand smaller frontier one full level
        if len(qa) <= len(qb):
            for _ in range(len(qa)):
                u = qa.popleft(); du = da[u] + 1
                r, c = divmod(u, C)
                # neighbors: up down left right
                if r > 0:
                    v = u - C
                    if flat[v] != WALL and da[v] < 0:
                        if db[v] >= 0: return du + db[v]
                        da[v] = du; qa.append(v)
                if r < Rm1:
                    v = u + C
                    if flat[v] != WALL and da[v] < 0:
                        if db[v] >= 0: return du + db[v]
                        da[v] = du; qa.append(v)
                if c > 0:
                    v = u - 1
                    if flat[v] != WALL and da[v] < 0:
                        if db[v] >= 0: return du + db[v]
                        da[v] = du; qa.append(v)
                if c < Cm1:
                    v = u + 1
                    if flat[v] != WALL and da[v] < 0:
                        if db[v] >= 0: return du + db[v]
                        da[v] = du; qa.append(v)
        else:
            for _ in range(len(qb)):
                u = qb.popleft(); du = db[u] + 1
                r, c = divmod(u, C)
                if r > 0:
                    v = u - C
                    if flat[v] != WALL and db[v] < 0:
                        if da[v] >= 0: return du + da[v]
                        db[v] = du; qb.append(v)
                if r < Rm1:
                    v = u + C
                    if flat[v] != WALL and db[v] < 0:
                        if da[v] >= 0: return du + da[v]
                        db[v] = du; qb.append(v)
                if c > 0:
                    v = u - 1
                    if flat[v] != WALL and db[v] < 0:
                        if da[v] >= 0: return du + da[v]
                        db[v] = du; qb.append(v)
                if c < Cm1:
                    v = u + 1
                    if flat[v] != WALL and db[v] < 0:
                        if da[v] >= 0: return du + da[v]
                        db[v] = du; qb.append(v)
    return -1

def solve_text(text):
    toks = text.split()
    if not toks:
        return []
    it = iter(toks)
    T = int(next(it))
    out = []
    # Re-split by lines is safer for grids without spaces; tokens approach works
    # because each grid row is one token of length C (no spaces inside rows).
    rows = toks[1:]
    i = 0
    for _ in range(T):
        if i >= len(rows): break
        R = int(rows[i]); C = int(rows[i+1]); i += 2
        grid = rows[i:i+R]; i += R
        out.append(str(solve_one(grid, R, C)))
    return out

def main():
    inp_dir = '/input'
    if os.path.isdir(inp_dir):
        files = sorted(f for f in os.listdir(inp_dir) if f.endswith('.in'))
        if files:
            os.makedirs('/output', exist_ok=True)
            for f in files:
                with open(os.path.join(inp_dir, f), 'rb') as fh:
                    text = fh.read().decode()
                res = solve_text(text)
                with open(os.path.join('/output', f[:-3] + '.out'), 'w') as fh:
                    fh.write('\n'.join(res) + ('\n' if res else ''))
            return
    data = sys.stdin.read()
    res = solve_text(data)
    sys.stdout.write('\n'.join(res) + ('\n' if res else ''))

if __name__ == '__main__':
    main()
