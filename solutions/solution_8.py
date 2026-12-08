from math import sqrt, ceil

def parse_input(filename):
    with open(filename, 'r') as f:
        seed, start, length = [line.strip().split()[-1] for line in f.readlines()]

    return seed, int(start), int(length)

def find_password(seed, start, length):
    s = len(seed)
    pword_idx = range(start, start + length)
    password = ""

    for idx in pword_idx:
        i = idx

        while i > s:
            n = ceil((sqrt(1 + 8*(i - s)) - 1) / 2)
            k = i - (s + n*(n - 1) // 2)
            i = 2 * n - k

        password += seed[i - 1]

    return password

######

def test_part_1():
    assert find_password("abcde", 60, 8) == "dceacbed"

def test_part_2():
    assert find_password("abcde", 100000000000060, 8) == "edebcaac"

######

if __name__ == "__main__":
    test_part_1()
    test_part_2()
    
    seed, start, length = parse_input("../inputs/input_8.txt")
    p1_sol = find_password(seed, start, length)

    p2_sol = find_password(seed, start + 100000000000000, length)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")