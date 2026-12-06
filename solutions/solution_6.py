from math import sqrt

def parse_input(filename):
    
    with open(filename, 'r') as f:
        connections = [line.strip() for line in f]

    graph = {}
    # construct the graph as given, making sure each connection is bi-directional
    for connection in connections:
        node_str, child_list = connection.split("-")
        node = int(node_str)
        children = [int(c) for c in child_list.split(",")]
        graph[node] = children
        for child in children:
            if child not in graph:
                graph[child] = [node]

    # fill in missing connections
    for node, child in graph.items():
        children = graph[node]
        for child in children:
            existing = graph[child]
            if node not in existing:
                graph[child].append(node)

    return graph

def make_grid(graph):
    # pick a corner - they only have two connections
    for node in graph.keys():
        if len(graph[node]) == 2:
            corner = node
            break

    # pick a direction from this corner, and follow it to form the top row
    n = int(sqrt(len(graph)))
    current = graph[corner][0]
    row = [corner, current]
    placed = {corner, current}

    while len(graph[current]) > 2:
        children = graph[current]
        for child in children:
            if child not in placed and len(graph[child]) <= 3:
                row.append(child)
                placed.add(child)
                current = child

    # from there, we can do each subsequent row - the element below a parent element
    # will be the only unused child
    grid = [row]
    for i in range(1, n):
        row = [0] * n
        for j in range(n):
            parent = grid[i - 1][j]
            children = graph[parent]
            for child in children:
                if child not in placed:
                    row[j] = child
                    placed.add(child)

        grid.append(row)

    return grid

def part_1(grid):
    mid = len(grid) // 2
    return grid[mid][mid]

def part_2(grid, goal, coords):
    # current coordinates of the three targets and goal point
    n = len(grid)
    current = {}
    for i in range(n):
        for j in range(n):
            k = grid[i][j]
            if k in coords:
                current[k] = [i, j]
            elif k == goal:
                goal_coords = [i, j]

    # do we need a flip? Take the signed area of both triangles
    cross_curr = (current[2][0] - current[1][0]) * (current[3][1] - current[1][1]) \
        - (current[2][1] - current[1][1]) * (current[3][0] - current[1][0])
    cross_target = (coords[2][0] - coords[1][0]) * (coords[3][1] - coords[1][1]) \
        - (coords[2][1] - coords[1][1]) * (coords[3][0] - coords[1][0])

    # if the signs are opposite, we need to flip the coordinates
    if cross_curr * cross_target < 0:
        goal_coords[1] = n - 1 - goal_coords[1]
        for id, point in current.items():
            current[id] = [point[0], n - 1 - point[1]]

    # rotate until the desired orientation
    # in the correct orientation, the vector from point 1 to 2 will match the target
    target_vec = [coords[2][0] - coords[1][0], coords[2][1] - coords[1][1]]
    current_vec = [current[2][0] - current[1][0], current[2][1] - current[1][1]]
    
    while current_vec[0] != target_vec[0] or current_vec[1] != target_vec[1]:
        goal_coords[0], goal_coords[1] = goal_coords[1], n - 1 - goal_coords[0]
        for id, point in current.items():
            current[id] = [point[1], n - 1 - point[0]]
        current_vec = [current[2][0] - current[1][0], current[2][1] - current[1][1]]

    # finally find the correct translation
    trans_x = coords[1][0] - current[1][0]
    trans_y = coords[1][1] - current[1][1]

    return [goal_coords[0] + trans_x, goal_coords[1] + trans_y]

######

TEST_RESULT_1 = 6

TEST_GOAL_2 = 7
TEST_COORDS_2 = {1: [11, 20], 2: [10,22], 3: [12,20]}
TEST_RESULT_2 = [12, 22]

def test_part_1(test_grid):
    assert part_1(test_grid) == TEST_RESULT_1

def test_part_2(test_grid):
    assert part_2(test_grid, TEST_GOAL_2, TEST_COORDS_2) == TEST_RESULT_2

######

if __name__ == "__main__":
    test_graph = parse_input("../inputs/test_input_6.txt")
    test_grid = make_grid(test_graph)
    test_part_1(test_grid)
    test_part_2(test_grid)
    
    graph = parse_input("../inputs/input_6.txt")
    grid = make_grid(graph)
    
    p1_sol = part_1(grid)
    p2_sol = part_2(grid, 2026, {1: [47, 30], 2: [29,59], 3: [56,35]})

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")