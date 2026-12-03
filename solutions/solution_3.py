from itertools import combinations

def parse_input(filename):
    with open(filename, 'r') as f:
        res = [line.strip() for line in f.readlines()]
    return res

def part_1(map):
    
    m = len(map)
    n = len(map[0])

    squares = 0
    for i in range(m - 1):
        trees = []
        for j in range(n):
            if map[i][j] == "#":
                trees.append(j)

        for k, l in combinations(trees, 2):
            side = l - k
            if i + side < m and map[i + side][k] == "#" and map[i + side][l] == "#":
                squares += 1

    return squares

def part_2(map):
    
    m = len(map)
    n = len(map[0])

    trees = {}
    for i in range(m):
        for j in range(n):
            if map[i][j] == "#":
                trees[(i, j)] = True
    
    squares = 0
    for k, l in combinations(trees, 2):
  
        rise = l[0] - k[0]
        run = l[1] - k[1]

        if run > 0 and rise >= 0:
            corner1 = (k[0] + run, k[1] - rise)
            corner2 = (l[0] + run, l[1] - rise)

            if corner1 in trees and corner2 in trees:
                squares += 1

    return squares

######

TEST_INPUT_1 = [
    ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"],
    [".##..", ".##.#", ".....", "#.##.", "..##."],
    ["#####", "#####", "#####", "#####", "#####"]
]
TEST_RESULT_1 = [1, 2, 30]

TEST_INPUT_2 = [
    [".#...", "....#", ".....", "#....", "...#."],
    ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"],
    ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]
]
TEST_RESULT_2 = [1, 5, 196]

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

    map = parse_input("../inputs/input_3.txt")
    p1_sol = part_1(map)
    p2_sol = part_2(map)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")