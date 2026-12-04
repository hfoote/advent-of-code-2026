from collections import defaultdict

def parse_input(filename):
    with open(filename, 'r') as f:
        res = [line.strip() for line in f.readlines()]
    return res

def check_set(code):
    n = len(code)
    if (n == 2 and "?" in code) or n == 1:
        return True
    return False

def part_1(barcodes):

    ins = 0
    for code in barcodes:
        n = len(code)

        for k in range(1, n+1):
            folded_codes = [set(code[i::k]) for i in range(k)]
            # the min number of instructions is k if each set 
            # contains no more than one color
            if all([check_set(f_code) for f_code in folded_codes]):
                break

        ins += k

    return ins

def part_2(barcodes):
    barcode = "".join(barcodes)
    return part_1([barcode])

            
######

TEST_INPUT_1 = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
TEST_RESULT_1 = 16

TEST_INPUT_2 = [
    "rro??","?g","?g???","??r?????","??g?","??","yy?v?o","???v",
    "b?g??","?y??v?or","????r?o","??","?????","?r??v?r"
]
TEST_RESULT_2 = 16

def test_part_1():
    assert part_1(TEST_INPUT_1) == TEST_RESULT_1

def test_part_2():
    assert part_2(TEST_INPUT_2) == TEST_RESULT_2

######

if __name__ == "__main__":
    test_part_1()
    test_part_2()

    barcodes = parse_input("../inputs/input_4.txt")
    p1_sol = part_1(barcodes)
    p2_sol = part_2(barcodes)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")
