from itertools import product
from collections import deque

class microwave:
    def __init__(self, start="0"):
        self.time = list(start)

    def press(self, button):
        if button[1] == "*":
            self.time = list(str(self.get_time() * int(button[2])))

        elif button[1] == "/":
            self.time = list(str(self.get_time() // int(button[2])))

        elif button[2:4] == "->":
            rep = []
            for i, c in enumerate(self.time):
                if c == button[1]:
                    rep.append(button[4])
                else:
                    rep.append(self.time[i])

            self.time = rep

        elif button == "[oct]":
            if self.time != ["0"]:
                quo = self.get_time()
                oct = []
                while quo > 0:
                    oct.append(str(quo % 8))
                    quo //= 8

                self.time = oct[::-1]

        elif button == "[bksp]":
            if len(self.time) <= 1:
                self.time = ["0"]
            else:
                self.time.pop()

        else:
            if self.time == ["0"]:
                self.time = [button[1]]
            else:
                self.time.append(button[1])

    def get_time(self):
        return int("".join(self.time))

    def run(self, buttons):
        for button in buttons:
            self.press(button)

        return self.get_time()

def parse_input(filename):
    with open(filename, 'r') as f:
        all_buttons = f.read()
        split_buttons = all_buttons.split(" ")
    return split_buttons

def part_1(buttons):
    # a sequence must start with adding a digit, otherwise it will be identical 
    # to a shorter sequence because the first press won't change the zero
    add_digits = {}
    for button in buttons:
        if len(button) == 3:
            add_digits[button] = True

    # no presses doesn't contribute
    # single presses only add to the total if they add a digit
    all_nums = set([int(digit[1]) for digit in add_digits.keys()])

    # If I was less lazy, I'd account for 0->something (and deleting single digits), 
    # but this is fast enough and I am lazy, so I'll just check every remaining combo. 
    two_presses = [seq for seq in product(buttons, repeat=2)]
    three_presses = [seq for seq in product(buttons, repeat=3)]
    sequences = two_presses + three_presses

    for seq in sequences:
        
        mic = microwave()
        all_nums.add(mic.run(seq))

    return sum(all_nums)

def part_2(buttons):
    nums = {0}
    queue = deque([0])

    while queue:
        start = queue.popleft()
        children = []
        for button in buttons:
            child = microwave(str(start)).run([button])
            if child < 10000 and child not in nums:
                nums.add(child)
                queue.append(child)

    return sum(nums)

######

TEST_INPUT = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
TEST_RESULT_1 = 4268

TEST_RESULT_2 = 35332647

def test_part_1():
    assert part_1(TEST_INPUT) == TEST_RESULT_1

def test_part_2():
    assert part_2(TEST_INPUT) == TEST_RESULT_2

######

if __name__ == "__main__":
    test_part_1()
    test_part_2()

    buttons = parse_input("../inputs/input_5.txt")
    
    p1_sol = part_1(buttons)
    p2_sol = part_2(buttons)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")