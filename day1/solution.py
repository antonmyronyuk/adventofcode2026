from collections import Counter

with open("input.txt") as input_file:
    nums = list(map(int, input_file.read().strip().split("\n")))

counts = Counter(nums).most_common()

print(counts[0][0] * counts[1][0] * counts[2][0])  # part 1
print(counts[-1][0] * counts[-2][0] * counts[-3][0])  # part 2
