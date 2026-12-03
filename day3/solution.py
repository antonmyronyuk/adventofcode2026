field = [list(line) for line in open("input.txt").read().strip().split("\n")]
n, m = len(field), len(field[0])

res1 = 0
for i in range(n):
    for j in range(m):
        for size in range(1, min(n - i, m - j)):
            res1 += (
                "#"
                == field[i][j]
                == field[i + size][j]
                == field[i][j + size]
                == field[i + size][j + size]
            )

print(res1)  # part 1

res2 = 0
for i in range(n):
    for j in range(m):
        for size in range(1, min(n - i, m - j)):
            for rot in range(size):
                res2 += (
                    "#"
                    == field[i][j + rot]
                    == field[i + rot][j + size]
                    == field[i + size - rot][j]
                    == field[i + size][j + size - rot]
                )

print(res2)  # part 2
