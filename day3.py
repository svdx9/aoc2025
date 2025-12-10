import collections.abc as c


def get_lines(filename: str):
    with open(filename) as f:
        for line in f:
            l = line.strip()
            if l:
                yield l


def joltage(rating: str, jlength: int = 0) -> int:
    print("jj", rating, jlength)
    # jlength is the length of the voltage we require i.e. length of integer
    if jlength == 0:
        return 0
    if len(rating) == 0:
        return 0

    max_ = int(rating[0])
    pos = 0
    end = len(rating) - jlength + 1
    for i, r in enumerate(rating[1:end]):
        intr = int(r)
        if intr > max_:
            pos = i + 1
            max_ = intr
        # print("i", i, "r", r, "max", max_, "pos", pos)
    val_ = max_ * (10 ** (jlength - 1))
    # print("rating: ", rating, pos, end, val_)
    return val_ + joltage(
        rating[pos + 1 :],
        jlength - 1,
    )


def simple(ratings: c.Iterable[str]):
    total = 0
    for rating in ratings:
        j = joltage(rating, 12)
        print("->", rating, j)
        total += j
    return total


def main():
    # filename = "data/day3/sample.txt"
    filename = "data/day3/input.txt"
    t = simple(get_lines(filename))
    print(t)


if __name__ == "__main__":
    main()
