from collections import defaultdict

def parse_input(filename):
    with open(filename, 'r') as f:
        res = [line.strip() for line in f.readlines()]
    return res

def part_1(ids):
    freq = defaultdict(int)

    for id in ids:
        freq[id] += 1

    sorted_ids = sorted(freq.items(), key=lambda item: item[1], reverse=True)

    res = 1
    for i in range(3):
        res *= int(sorted_ids[i][0])

    return res

def part_2(ids):
    freq = defaultdict(int)

    for id in ids:
        freq[id] += 1

    sorted_ids = sorted(freq.items(), key=lambda item: item[1])

    res = 1
    for i in range(3):
        res *= int(sorted_ids[i][0])

    return res

######

TEST_INPUT = [
    "57", "57", "55", "57", "76", "78", "57", "45", "43", "78", "43",
    "76", "43", "78", "57", "45", "57", "76", "43", "43", "76"
]
TEST1_RESULT = 186276
TEST2_RESULT = 193050

def test_part_1():
    assert part_1(TEST_INPUT) == TEST1_RESULT

def test_part_2():
    assert part_2(TEST_INPUT) == TEST2_RESULT

######

if __name__ == "__main__":
    test_part_1()
    test_part_2()

    ids = parse_input("../inputs/input_1.txt")

    p1_sol = part_1(ids)
    print(f"Part 1 solution: {p1_sol}")

    p2_sol = part_2(ids)
    print(f"Part 2 solution: {p2_sol}")
