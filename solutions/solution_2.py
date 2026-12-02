from collections import defaultdict

def parse_input(filename):
    with open(filename, 'r') as f:
        res = f.read().strip()
    return res

def part_1(prog):
    key = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    dist = 0
    curr = "r"
    for move in prog:
        
        steps = key[move] - key[curr]

        if steps > 0:
            dist += steps
        else:
            dist += 6 + steps

        curr = move

    return dist

def part_2(prog):
    count = defaultdict(int)

    for move in prog:
        count[move] += 1

    dist = 0
    leap = 6
    for key in "rvbgyo":
        n = count[key]
        
        if n == 0:
            leap -= 1

        else:
            dist += leap + (n - 1) * 6
            leap = 5

    return dist

######

TEST_INPUT_1 = ["obbvb", "roygbv", "vbgyor", "vvvvvv"]
TEST_RESULT_1 = [16, 11, 30, 35]

TEST_INPUT_2 = ["rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv"]
TEST_RESULT_2 = [32, 33, 55, 103]

def test_part_1():
    for i, test_input in enumerate(TEST_INPUT_1):
        assert part_1(test_input) == TEST_RESULT_1[i]

def test_part_2():
    for i, test_input in enumerate(TEST_INPUT_2):
        assert part_2(test_input) == TEST_RESULT_2[i]

######

if __name__ == "__main__":
    test_part_1()
    test_part_2()

    prog = parse_input("../inputs/input_2.txt")
    p1_sol = part_1(prog)
    p2_sol = part_2(prog)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")