import os
import typing as t
import collections.abc as c


def debug(*args: t.Any) -> None:
    """Utility function to print debug messages."""
    if os.environ.get("DEBUG", "0") == "1":
        print(*args)


def get_rotations(filename: str) -> c.Generator[str, None, None]:
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line:
                yield line


def simple(rotations: c.Iterable[str], sz: int = 100, start: int = 50) -> int:
    password = 0
    position = start
    for rotation in rotations:
        direction, value = rotation[0], int(rotation[1:])
        if direction == "R":
            position += value
        elif direction == "L":
            position -= value
        debug("running", position)
        position = position % sz
        if position == 0:
            password += 1
        debug(rotation)
    return password


def _0x434C49434B(rotations: c.Iterable[str], sz: int = 100, start: int = 50) -> int:
    password = 0
    position = start
    new_pos = start
    for rotation in rotations:
        rot_dir, distance = rotation[0], int(rotation[1:])
        if distance == 0:
            continue
        num_rotations = distance // sz  # get the numer of full rotations
        remaining_distance = distance - (
            num_rotations * sz
        )  # get the remaining distance
        # get the new position
        if rot_dir == "R":
            new_pos = (position + remaining_distance) % sz
        elif rot_dir == "L":
            new_pos = (position - remaining_distance) % sz
        else:
            continue
        # now work out if we crossed, or landed on zero
        if new_pos == 0:
            num_rotations += 1
        elif position == 0:
            pass  # already counted
        elif rot_dir == "R" and new_pos < position:
            num_rotations += 1
        elif rot_dir == "L" and new_pos > position:
            num_rotations += 1
        password += num_rotations
        debug(
            "pos",
            position,
            "rot",
            rotation,
            "new_pos",
            new_pos,
            "num_rot",
            num_rotations,
            "pw",
            password,
            "dist",
            distance,
        )
        position = new_pos
    return password


if __name__ == "__main__":
    filename = "data/day1/input.txt"
    # pw = simple(rotations=get_rotations(filename))
    pw = _0x434C49434B(rotations=get_rotations(filename))
    print(f"Password: {pw}")
