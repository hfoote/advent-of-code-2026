def parse_input(filename):
    with open(filename, 'r') as f:
        res = [list(line.strip()) for line in f.readlines()]

    return res

def determine_neighbors(pcb, i, j):
    if i == 0:
        t = "wall"
    else:
        top = pcb[i - 1][j]
        if top in {"|", "F", "7"}:
            t = "connect"
        elif top == ".":
            t = "free"
        else:
            t = "wall"

    if i == len(pcb) - 1:
        b = "wall"
    else:
        bottom = pcb[i + 1][j]
        if bottom in {"|", "L", "J"}:
            b = "connect"
        elif bottom == ".":
            b = "free"
        else:
            b = "wall"

    if j == 0:
        l = "wall"
    else:
        left = pcb[i][j - 1]
        if left in {"-", "L", "F"}:
            l = "connect"
        elif left == ".":
            l = "free"
        else:
            l = "wall"

    if j == len(pcb[0]) - 1:
        r = "wall"
    else:
        right = pcb[i][j + 1]
        if right in {"-", "7", "J"}:
            r = "connect"
        elif right == ".":
            r = "free"
        else:
            r = "wall"

    return [t, b, l, r]

def possible_traces(neighbors):
    t, b, l, r = neighbors
    if t == "connect" and b == "connect":
        return ["|"]
    if t == "connect" and l == "connect":
        return ["J"]
    if t == "connect" and r == "connect":
        return ["L"]
    if l == "connect" and r == "connect":
        return ["-"]
    if b == "connect" and l == "connect":
        return ["7"]
    if b == "connect" and r == "connect":
        return ["F"]
    
    possible = set()
    if t == "connect":
        if b == "free":
            possible.add("|")
        if l == "free":
            possible.add("J")
        if r == "free":
            possible.add("L")
    elif b == "connect":
        if t == "free":
            possible.add("|")
        if l == "free":
            possible.add("7")
        if r == "free":
            possible.add("F")
    elif l == "connect":
        if t == "free":
            possible.add("J")
        if b == "free":
            possible.add("7")
        if r == "free":
            possible.add("-")
    elif r == "connect":
        if t == "free":
            possible.add("L")
        if l == "free":
            possible.add("-")
        if b == "free":
            possible.add("F")
    else:
        if t == "free" and b == "free":
            possible.add("|")
        if t == "free" and l == "free":
            possible.add("J")
        if t == "free" and r == "free":
            possible.add("L")
        if l == "free" and r == "free":
            possible.add("-")
        if b == "free" and l == "free":
            possible.add("7")
        if b == "free" and r == "free":
            possible.add("F")

    return possible

def traverse_until_damaged(pcb, dir, start_i, start_j):
    i = start_i
    j = start_j
    trace = pcb[i][j]

    while trace != ".":
        if trace == '|':
            if dir == "u":
                i -= 1
            elif dir == "d":
                i += 1
        elif trace == "-":
            if dir == "r":
                j += 1
            elif dir == "l":
                j -= 1
        elif trace == "F":
            if dir == "u":
                j += 1
                dir = "r"
            elif dir == "l":
                i += 1
                dir = "d"
        elif trace == "7":
            if dir == "u":
                j -= 1
                dir = "l"
            elif dir == "r":
                i += 1
                dir = "d"
        elif trace == "L":
            if dir == "d":
                j += 1
                dir = "r"
            elif dir == "l":
                i -= 1
                dir = "u"
        elif trace == "J":
            if dir == "d":
                j -= 1
                dir = "l"
            elif dir == "r":
                i -= 1
                dir = "u"

        trace = pcb[i][j]

    return i, j

def determine_sure_traces(pcb):
    n = len(pcb)
    m = len(pcb[0])
    done = False

    while not done:
        done = True
        for i in range(n):
            for j in range(m):
                if pcb[i][j] != ".":
                    continue

                neighbors = determine_neighbors(pcb, i, j)
                possible = possible_traces(neighbors)

                if len(possible) == 1:
                    pcb[i][j] = possible.pop()
                    done = False

    return pcb

def determine_all_traces(pcb):
    n = len(pcb)
    m = len(pcb[0])
    done = False

    while not done:
        done = True
        for i in range(n):
            for j in range(m):
                if pcb[i][j] != ".":
                    continue

                neighbors = determine_neighbors(pcb, i, j)
                possible = possible_traces(neighbors)
   
                if len(possible) == 2:
                    directions = {
                        (i-1, j): [0, neighbors[0]], 
                        (i+1, j): [1, neighbors[1]], 
                        (i, j-1): [2, neighbors[2]],
                        (i, j+1): [3, neighbors[3]]
                    }
                    if neighbors[0] == "connect":
                        x, y = traverse_until_damaged(pcb, "u", i-1, j)
                    elif neighbors[1] == "connect":
                        x, y = traverse_until_damaged(pcb, "d", i+1, j)
                    elif neighbors[2] == "connect":
                        x, y = traverse_until_damaged(pcb, "l", i, j-1)
                    elif neighbors[3] == "connect":
                        x, y = traverse_until_damaged(pcb, "r", i, j+1)
            
                    path = directions.get((x,y))
                    if path is not None and path[1] == "free":
                        neighbors[path[0]] = "wall"
                        possible = possible_traces(neighbors)

                if len(possible) == 1:
                    pcb[i][j] = possible.pop()
                    done = False

    return pcb

def get_cost(pcb):
    key = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    cost = 0
    for i in range(len(pcb)):
        for j in range(len(pcb[0])):
            if pcb[i][j] in key:
                cost += key[pcb[i][j]] * (1 + i + 1000*j)

    return cost

def part_1(pcb):
    partial_pcb = determine_sure_traces(pcb)
    return get_cost(partial_pcb)

def part_2(pcb):
    partial_pcb = determine_sure_traces(pcb)
    filled_pcb = determine_all_traces(partial_pcb)
    return get_cost(filled_pcb)

######

TEST_INPUT = [
    [
        list("...#.."), list("......"), list("F...F."), 
        list("L..7.."), list("......"), list("...#..")
    ],
    [list("F-7"), list("|#|"), list("L-J")],
    [
        list(".........."), list(".|.F..|..."), list("..|....-.."), 
        list("...L.F-..J"), list("L...#...-."), list(".....-...|"), 
        list("..7#L..|.."), list("|........."), list("..||..-.-."), 
        list("..........")
    ]
]
TEST_RESULT_1 = [290521, 50104, 1853455]
TEST_RESULT_2 = [662985, 50104, 2663193]

def test_part_1():
    for i, test_input in enumerate(TEST_INPUT):
        assert part_1(test_input) == TEST_RESULT_1[i]

def test_part_2():
    for i, test_input in enumerate(TEST_INPUT):
        assert part_2(test_input) == TEST_RESULT_2[i]

######

if __name__ == "__main__":
    test_part_1()
    test_part_2()

    pcb = parse_input("../inputs/input_9.txt")
    p1_sol = part_1(pcb)
    p2_sol = part_2(pcb)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")