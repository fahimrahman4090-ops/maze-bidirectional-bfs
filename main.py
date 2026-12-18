"""Fastest maze shortest path: bidirectional breadth-first search.

Each maze is copied into a bytearray padded with a wall border, so a
move is just +/-1 or +/-width with no bounds or wrap-around checks:
the border stops every step off the grid, and rows cannot bleed
into each other. Two BFS frontiers grow level by level from S and
from E, always expanding the smaller one; the first level on which
a frontier steps onto a cell the other side has reached gives the
shortest distance (the minimum meeting over that whole level).
Distance lists double as the visited marks.

Reads /input/<id>.in, writes one answer per maze to
/output/<id>.out (stdin/stdout when run by hand with no /input).
"""
import os
import sys

WALL = 35  # '#'


def shortest(rows):
    cols = len(rows[0])
    width = cols + 2
    grid = bytearray(b"#" * (width * (len(rows) + 2)))
    pos = width + 1
    for row in rows:
        grid[pos:pos + cols] = row
        pos += width
    start = grid.find(83)   # 'S'
    goal = grid.find(69)    # 'E'
    size = len(grid)
    dist_f = [-1] * size
    dist_b = [-1] * size
    dist_f[start] = 0
    dist_b[goal] = 0
    front_f = [start]
    front_b = [goal]
    depth_f = 0
    depth_b = 0
    while front_f and front_b:
        # Expand the smaller frontier by one level.
        if len(front_f) <= len(front_b):
            front, dist, other = front_f, dist_f, dist_b
            depth = depth_f
        else:
            front, dist, other = front_b, dist_b, dist_f
            depth = depth_b
        nxt = []
        append = nxt.append
        nd = depth + 1
        best = -1
        # Neighbours unrolled: no tuple is built per cell.
        for cell in front:
            nb = cell - 1
            seen = other[nb]
            if seen >= 0:
                total = nd + seen
                if best < 0 or total < best:
                    best = total
            elif dist[nb] < 0 and grid[nb] != WALL:
                dist[nb] = nd
                append(nb)
            nb = cell + 1
            seen = other[nb]
            if seen >= 0:
                total = nd + seen
                if best < 0 or total < best:
                    best = total
            elif dist[nb] < 0 and grid[nb] != WALL:
                dist[nb] = nd
                append(nb)
            nb = cell - width
            seen = other[nb]
            if seen >= 0:
                total = nd + seen
                if best < 0 or total < best:
                    best = total
            elif dist[nb] < 0 and grid[nb] != WALL:
                dist[nb] = nd
                append(nb)
            nb = cell + width
            seen = other[nb]
            if seen >= 0:
                total = nd + seen
                if best < 0 or total < best:
                    best = total
            elif dist[nb] < 0 and grid[nb] != WALL:
                dist[nb] = nd
                append(nb)
        if best >= 0:
            return best
        if front is front_f:
            front_f = nxt
            depth_f = nd
        else:
            front_b = nxt
            depth_b = nd
    return -1


def run(data):
    answers = []
    for maze in data.strip(b"\n").split(b"\n\n"):
        if maze:
            answers.append(str(shortest(maze.split(b"\n"))))
    return "\n".join(answers) + ("\n" if answers else "")


def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError):
        sys.stdout.write(run(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as handle:
        answer = run(handle.read())
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
