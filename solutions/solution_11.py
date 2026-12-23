def parse_input(filename):
    with open(filename, 'r') as f:
        instructions = []
        for line in f.readlines():
            l = line.split()
            if l[3] == "+":
                instructions.append(["+", int(l[4]), None, None])
            elif l[3] == "-":
                instructions.append(["-", int(l[2]), None, None])

            condition = l[-2]
            if condition == ">" or condition == "<":
                instructions[-1][2] = condition
                instructions[-1][3] = int(l[-1])

    return instructions

def insert_range(intervals, new_interval):
    result = []

    i = 0
    while i < len(intervals) and new_interval[0] > intervals[i][1]:
        result.append(intervals[i])
        i += 1
    
    while i < len(intervals) and new_interval[1] >= intervals[i][0]:
        new_interval[0] = min(new_interval[0], intervals[i][0])
        new_interval[1] = max(new_interval[1], intervals[i][1])
        i += 1

    result.append(new_interval)
    result += intervals[i:]

    return result

def collapse_ranges(intervals):
    result = []
    for i, interval in enumerate(intervals):
        if i > 0 and interval[0] - result[-1][1] <= 1:
            result[-1][1] = max(interval[1], result[-1][1])
        else:
            result.append(interval)

    return result

def merge_ranges(intervals_1, intervals_2):

    if intervals_1 == [[]]:
        return intervals_2
    if intervals_2 == [[]]:
        return intervals_1

    if intervals_1[0][0] > intervals_2[0][0]:
        intervals_1, intervals_2 = intervals_2, intervals_1

    i = 0
    while i < len(intervals_1) and intervals_1[0][1] < intervals_2[0][0]:
        i += 1
    non_overlap = intervals_1[:i]

    while i < len(intervals_1):
        intervals_2 = insert_range(intervals_2, intervals_1[i])
        i += 1

    return collapse_ranges(non_overlap + intervals_2)

def reverse_op(intervals, op, num):
    result = []
    for interval in intervals:
        if op == "+":
            new_int = [i - num for i in interval]
        elif op == "-":
            new_int = [num - i for i in interval]

        if new_int[1] < new_int[0]:
            new_int[0], new_int[1] = new_int[1], new_int[0]

        result.append(new_int)

    return sorted(result, key=lambda x: x[0])

def apply_condition(intervals, cond, thres, reverse=False):
    n = len(intervals)

    if not reverse:
        if cond == ">":
            i = 0
            while i < n and intervals[i][1] <= thres:
                i += 1
            if i == n:
                return [[]]
            
            intervals[i][0] = max(thres + 1, intervals[i][0])
            return intervals[i:]
        
        if cond == "<":
            i = n - 1
            while i >= 0 and intervals[i][0] >= thres:
                i -= 1
            if i == -1:
                return [[]]
            
            intervals[i][1] = min(thres - 1, intervals[i][1])
            return intervals[:i + 1]
        
    else:
        if cond == ">":
            i = n - 1
            while i >= 0 and intervals[i][0] > thres:
                i -= 1
            if i == -1:
                return [[]]
            
            intervals[i][1] = min(thres, intervals[i][1])
            return intervals[:i + 1]

        if cond == "<":
            i = 0
            while i < n and intervals[i][1] < thres:
                i += 1
            if i == n:
                return [[]]

            intervals[i][0] = max(thres, intervals[i][0])
            return intervals[i:]

def count_nums(intervals):
    res = 0
    for int in intervals:
        res += int[1] - int[0] + 1

    return res

def part_1(instructons, acc=2026):
    for op, num, cond, thres in instructons:
        if (cond == ">" and acc <= thres) or (cond == "<" and acc >= thres):
            continue

        if op == "+":
            acc += num
        elif op == "-":
            acc = num - acc

    return acc

def part_2(instructions, target=2026): 

    ranges = [[target, target]]
    for op, num, cond, thres in instructions[::-1]:
        new_ranges = reverse_op(ranges, op, num)
        if cond:
            keep_new = apply_condition(new_ranges, cond, thres, reverse=False)
            keep_old = apply_condition(ranges, cond, thres, reverse=True)
            ranges = merge_ranges(keep_new, keep_old)
        else:
            ranges = new_ranges
        
    return count_nums(ranges)

######

TEST_RESULT_1 = 3545
TEST_RESULT_2 = 40

def test_part_1(program):
    assert part_1(program) == TEST_RESULT_1

def test_part_2(program):
    assert part_2(program) == TEST_RESULT_2

######

if __name__ == "__main__":
    test_instructions = parse_input("../inputs/test_input_11.txt")
    test_part_1(test_instructions)
    test_part_2(test_instructions)

    instructions = parse_input("../inputs/input_11.txt")
    p1_sol = part_1(instructions)
    p2_sol = part_2(instructions)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")