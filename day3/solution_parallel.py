from concurrent.futures import ProcessPoolExecutor

field = [list(line) for line in open("input.txt").read().strip().split("\n")]
n, m = len(field), len(field[0])


def count_squares(i):
    res = 0
    for j in range(m):
        for size in range(1, min(n - i, m - j)):
            res += (
                "#"
                == field[i][j]
                == field[i + size][j]
                == field[i][j + size]
                == field[i + size][j + size]
            )
    return res


def count_rotated_squares(i):
    res = 0
    for j in range(m):
        for size in range(1, min(n - i, m - j)):
            for rot in range(size):
                res += (
                    "#"
                    == field[i][j + rot]
                    == field[i + rot][j + size]
                    == field[i + size - rot][j]
                    == field[i + size][j + size - rot]
                )
    return res


if __name__ == "__main__":
    with ProcessPoolExecutor() as executor:
        res1 = sum(executor.map(count_squares, range(n)))
        print(res1)  # part 1

        res2 = sum(executor.map(count_rotated_squares, range(n)))
        print(res2)  # part 2
