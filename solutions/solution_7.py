from z3 import Solver, Real, sat

def parse_input_part_1(filename):
    known = {}
    relative = {}
    between = {}

    with open(filename, "r") as f:
        for line in f.readlines():
            comp = line.split()

            if comp[2] == "at":
                known[comp[0]] = [int(coord) for coord in comp[-1].split(",")]

            elif comp[-2] == "from":
                relative[comp[0]] = [comp[-1], [int(coord) for coord in comp[2].split(",")]]

            elif comp[2] == "between":
                between[comp[0]] = [comp[3], comp[5]]

    return known, relative, between

def find_path(goal, known, relative, between):
    
    if goal in known:
        return known[goal]
    
    elif goal in relative:
        other_point, rel_coords = relative[goal]
        other_coords = find_path(other_point, known, relative, between)
        goal_coords = [other_coords[i] + rel_coords[i] for i in range(2)]
    
    elif goal in between:
        point1, point2 = between[goal]
        point1_coords = find_path(point1, known, relative, between)
        point2_coords = find_path(point2, known, relative, between)
        goal_coords = [(point1_coords[i] + point2_coords[i]) // 2 for i in range(2)]

    known[goal] = goal_coords
    return goal_coords

def part_1(known, relative, between):
    return find_path("SHOVEL", known, relative, between)

# we'll need to re-parse the file, as I discovered there are multiple instructions for
# some points, so the dicts I used for part 1 will be useless here. I suppose this would
# work for part 1 too, but I'll keep the recursion solution because it's fun
def part_2():

    sx = Solver()
    sy = Solver()

    with open("../inputs/input_7.txt", "r") as f:
        for line in f.readlines():
            comp = line.split()
            point = comp[0]

            if comp[2] == "at":
                coords = [int(coord) for coord in comp[-1].split(",")]

                x = Real(point+'x')
                y = Real(point+'y')

                sx.add(x == coords[0])
                sy.add(y == coords[1])

            elif comp[-2] == "from":
                other_point = comp[-1] 
                rel_coords = [int(coord) for coord in comp[2].split(",")]

                x1 = Real(point+'x')
                y1 = Real(point+'y')
                x2 = Real(other_point+'x')
                y2 = Real(other_point+'y')
 
                sx.add(x1 == x2 + rel_coords[0])
                sy.add(y1 == y2 + rel_coords[1])

            elif comp[2] == "between":
                other_point1 = comp[3] 
                other_point2 = comp[5]

                x1 = Real(point+'x')
                y1 = Real(point+'y')
                x2 = Real(other_point1+'x')
                y2 = Real(other_point1+'y')
                x3 = Real(other_point2+'x')
                y3 = Real(other_point2+'y')

                sx.add(2 * x1 == x2 + x3)
                sy.add(2 * y1 == y2 + y3)        
 
    if sx.check() == sat and sy.check() == sat:
        X_x = sx.model()[Real("Xx")]
        X_y = sy.model()[Real("Xy")]
        
        return [X_x, X_y]
    
    else:
        print("No solution!")

######

TEST_RESULT_1 = [10185,13797]

def test_part_1(test_known, test_relative, test_between):
    assert part_1(test_known, test_relative, test_between) == TEST_RESULT_1

######

if __name__ == "__main__":
    test_known, test_relative, test_between = parse_input_part_1("../inputs/test_input_7.txt")
    test_part_1(test_known, test_relative, test_between)
    
    known, relative, between = parse_input_part_1("../inputs/input_7.txt")
    p1_sol = part_1(known, relative, between)

    p2_sol = part_2()

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")