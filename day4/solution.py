import math

barcodes = open("input.txt").read().strip().split("\n")

def is_same_pattern(pattern1, pattern2):
    return all(c1 == c2 or c1 == "?" or c2 == "?" for c1, c2 in zip(pattern1, pattern2))


def is_same_all_patterns(patterns):
    for i in range(len(patterns) - 1):
        for j in range(i + 1, len(patterns)):
            if not is_same_pattern(patterns[i], patterns[j]):
                return False

    return True

def get_pattern_size(barcode):
    size = len(barcode)
    for i in range(1, size):
        patterns = [barcode[i * n:i * n + i] for n in range(math.ceil(size / i))]
        if is_same_all_patterns(patterns):
            return i

    return size


print(sum(get_pattern_size(barcode) for barcode in barcodes))  # part 1
print(get_pattern_size("".join(barcodes)))  # part 2
