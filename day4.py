import collections.abc as c
import os
import typing as t


def debug(*args: t.Any) -> None:
    """Utility function to print debug messages."""
    if os.environ.get("DEBUG", "0") == "1":
        print(*args)


def get_lines(filename: str):
    with open(filename) as f:
        for line in f:
            line = line.strip()
            if line:
                yield line


def build_grid(lines: c.Iterator[str]):
    grid: list[str] = []
    for line in lines:
        grid.append(line)
    return grid


def get_accessible(grid: list[str], threshold: int = 4) -> list[tuple[int, int]]:
    rv: list[tuple[int, int]] = []
    if len(grid) == 0:
        return rv
    # count the number of cells with nbr count < num_nbr
    len_y = len(grid)
    len_x = len(grid[0])  # assume each row has same
    count = 0
    for y in range(len_y):
        for x in range(len_x):
            debug(x, y, grid[y][x])
            if grid[y][x] != "@":
                continue
            n = nbr_count(grid, x, y)
            if n < threshold:
                rv.append((x, y))
            debug("x", x, "y", y, "nbr", n, "count", count)
    return rv


def nbr_count(grid: list[str], x: int, y: int) -> int:
    debug("-")
    len_y = len(grid)
    len_x = len(grid[0])  # assume each row has same
    min_i = max(0, x - 1)
    max_i = min(len_x - 1, x + 1)

    min_j = max(0, y - 1)
    max_j = min(len_y - 1, y + 1)
    debug("x", x, "min_i", min_i, "max_i", max_i, "len_x", len_x)
    debug(min_i, max_i, min_j, max_j)
    count = 0
    for i in range(min_i, max_i + 1):
        for j in range(min_j, max_j + 1):
            if i == x and j == y:
                continue
            debug("i", i, "j", j, "count", count, max_i, max_j, len_x, len_y)
            if grid[j][i] == "@":
                count += 1
    return count


def replace(grid: list[str], positions: list[tuple[int, int]], void: str = "x"):
    for position in positions:
        grid[position[1]] = (
            grid[position[1]][: position[0]]
            + void
            + grid[position[1]][position[0] + 1 :]
        )


# def get_pos(grid: []str, x:int ,y: int) -> str:
def get_pos(grid: list[str], x: int, y: int):
    debug(grid)
    if y >= len(grid):
        return ""
    if x >= len(grid[y]):
        return ""
    return grid[y][x]


def remove_and_count(grid: list[str]) -> int:
    count = 0
    accessible = 0
    while True:
        accessible = get_accessible(grid)
        count += len(accessible)
        if len(accessible) == 0:
            break
        # replace
        replace(grid, accessible)
    return count


def count_accessible(grid: list[str]) -> int:
    a = get_accessible(grid)
    return len(a)


def main():
    filename = "data/day4/input.txt"
    grid = build_grid(get_lines(filename))
    print(remove_and_count(grid))
    # nbr_count(grid, 0, 2)
    return


if __name__ == "__main__":
    main()
