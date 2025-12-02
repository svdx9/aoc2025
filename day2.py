import os
import typing as t
import collections.abc as c


def debug(*args: t.Any) -> None:
    """Utility function to print debug messages."""
    if os.environ.get("DEBUG", "0") == "1":
        print(*args)


def get_ranges(
    filename: str, buffer_sz: int = 1024
) -> c.Generator[tuple[int, int], None, None]:
    range = ""
    with open(filename, "r") as file:
        chunk = file.read(buffer_sz)
        for char in chunk:
            if char == ",":
                start, end = map(int, range.split("-"))
                yield start, end
                range = ""
            else:
                range += char
        start, end = map(int, range.split("-"))
        yield start, end


def is_invalid_id(id_: str) -> bool:
    # number has to be repeated twice, so odd length is invalid
    if len(id_) % 2 == 1:
        return False
    # stepwise iterate through the string, checking pairs, if they are not the same return False
    step = len(id_) // 2
    for i in range(0, len(id_) // 2):
        # print(i, step, id_)
        if id_[i] != id_[i + step]:
            return False
    return True


def is_invalid_ext(id_: str) -> bool:
    # Now, an ID is invalid if it is made only of some sequence of digits repeated at least twice.
    # So, 12341234 (1234 two times), 123123123 (123 three times), 1212121212 (12 five times),
    # and 1111111 (1 seven times) are all invalid IDs.
    # take the first n chars of the string, and check if the next n chars match
    # until reach the end of the string
    # only need to check up to half the length of the string
    for i in range(1, len(id_) // 2 + 1):
        # i is the length of the chunk
        chunk = id_[:i]
        # if the length of the string is not a multiple of the chunk length, skip
        if len(id_) % i != 0:
            continue
        # now compose a test string equal to the length of id_ divided by chunk length
        repeat_len = len(id_) // len(chunk)
        test_s = chunk * repeat_len
        # print(test_s, id_)
        if id_ == test_s:
            return True
    # we didn't find a repeating pattern
    return False


def solve(id_ranges: c.Iterable[tuple[int, int]]) -> None:
    # total = 0
    sum = 0
    for id_range in id_ranges:
        start, end = id_range
        for id_ in range(start, end + 1):
            if is_invalid_ext(str(id_)):
                print("invalid_id", id_)
                sum += id_
    print("Sum of all invalid IDs:", sum)


if __name__ == "__main__":
    filename = "data/day2/input.txt"
    solve(get_ranges(filename))
