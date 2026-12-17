import os

# Byte translation table: a wall cell becomes 1, every open cell becomes 0.
# The search then keeps one signed distance per cell in a plain list:
# 0 = not reached yet, 1 = wall, d + 2 = reached from S in d moves,
# -(d + 2) = reached from E in d moves.
TABLE = bytes([0] * 35 + [1] + [0] * 220)


def solve(rows):
    width = len(rows[0]) + 2
    wall = b"#" * width
    # Pad the maze with a wall border so every neighbour offset is safe:
    # left and right can never wrap onto the previous or next row.
    grid = wall + b"#" + b"##".join(rows) + b"#" + wall
    dist = list(grid.translate(TABLE))
    start = grid.find(83)  # 'S'
    goal = grid.find(69)  # 'E'
    dist[start] = 2
    dist[goal] = -2
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = None
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            # Grow the S side by one whole level.
            depth_a += 1
            code = depth_a + 2
            nxt = []
            append = nxt.append
            for cell in front_a:
                nb = cell - 1
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v < 0:
                    cand = depth_a - v - 2
                    if best is None or cand < best:
                        best = cand
                nb = cell + 1
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v < 0:
                    cand = depth_a - v - 2
                    if best is None or cand < best:
                        best = cand
                nb = cell - width
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v < 0:
                    cand = depth_a - v - 2
                    if best is None or cand < best:
                        best = cand
                nb = cell + width
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v < 0:
                    cand = depth_a - v - 2
                    if best is None or cand < best:
                        best = cand
            front_a = nxt
        else:
            # Grow the E side by one whole level.
            depth_b += 1
            code = -depth_b - 2
            nxt = []
            append = nxt.append
            for cell in front_b:
                nb = cell - 1
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v > 1:
                    cand = depth_b + v - 2
                    if best is None or cand < best:
                        best = cand
                nb = cell + 1
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v > 1:
                    cand = depth_b + v - 2
                    if best is None or cand < best:
                        best = cand
                nb = cell - width
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v > 1:
                    cand = depth_b + v - 2
                    if best is None or cand < best:
                        best = cand
                nb = cell + width
                v = dist[nb]
                if v == 0:
                    dist[nb] = code
                    append(nb)
                elif v > 1:
                    cand = depth_b + v - 2
                    if best is None or cand < best:
                        best = cand
            front_b = nxt
        # Any path the two searches have not met on yet is at least
        # depth_a + depth_b + 1 moves long, so a meeting at that length
        # or shorter cannot be beaten.
        if best is not None and best <= depth_a + depth_b + 1:
            return best
    return -1 if best is None else best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = []
    for maze in data.split(b"\n\n"):
        maze = maze.strip(b"\n")
        if not maze:
            continue
        rows = [row.rstrip(b"\r") for row in maze.split(b"\n")]
        answers.append(str(solve(rows)))
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
