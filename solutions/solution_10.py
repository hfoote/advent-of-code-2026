from collections import deque
from heapq import heappush, heappop

DIRECTIONS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def parse_input(filename):
    with open(filename, 'r') as f:
        regions = f.read().split("\n\n")

    graphs = []
    goals = []
    robots = []
    for region in regions:
        mat = region.split("\n")
        n = len(mat)
        m = len(mat[0])

        graph = {}
        goal = []
        robot = []
        for i in range(n):
            for j in range(m):
                if mat[i][j] != "#":
                    neighbors = []
                    for direction in DIRECTIONS:
                        x = i + direction[0]
                        y = j + direction[1]
                        if mat[x][y] != "#":
                            neighbors.append((x, y))

                    graph[(i, j)] = [neighbors, None]

                    if mat[i][j] == "S":
                        goal.append((i, j))
                    elif mat[i][j] == "@":
                        robot.append((i, j))

        graphs.append(graph)
        goals.append(goal)
        robots.append(robot)

    return graphs, goals, robots

def find_distances(region_graphs, region_goals):
    
    for graph, goals in zip(region_graphs, region_goals):
        for goal in goals:
            graph[goal][1] = 0
            queue = deque()
            queue.append(goal)

            while queue:
                cur = queue.popleft()
                neighbors, cur_dist = graph[cur]

                for neighbor in neighbors:
                    if graph[neighbor][1] == None:
                        queue.append(neighbor)
                        graph[neighbor][1] = cur_dist + 1

    return region_graphs

def part_1(region_graphs, region_robots):
    res = 1
    for graphs, robots in zip(region_graphs, region_robots):
        region_steps = 0
        for robot in robots:
            region_steps += graphs[robot][1]

        res *= region_steps

    return res

def h(graph, robots):
    """Heuristic is the max distance of a robot to its shelter"""
    return max([graph[robot][1] for robot in robots])

def move_robots(graph, robots, direction):
    """returns the positions of the robots given a direction. 
    Robots don't move if they are unable to"""
    new_pos = []
    for robot in robots:
        new_coords = tuple([x + d for x, d in zip(robot, direction)])
        if new_coords in graph:
            new_pos.append(new_coords)
        else:
            new_pos.append(robot)
    return new_pos

def a_star(graph, robots):
    """A* algorithm using broadcast coordinates as nodes. Cost is the number of 
    instructions, heuristic is the max distance between a robot and its shelter.
    """
    start = tuple(robots)
    g_score = {start: 0}
    f_score = {start: h(graph, robots)}

    open_set = []
    heappush(open_set, (f_score[start], start))

    while open_set:
        cur_f, current = heappop(open_set)
        
        if h(graph, current) == 0:
            return g_score[current]

        for direction in DIRECTIONS:
            
            neighbor = tuple(move_robots(graph, current, direction))
            tentative_g_neighbor = g_score[current] + 1
            
            if tentative_g_neighbor < g_score.get(neighbor, float("inf")):
                g_score[neighbor] = tentative_g_neighbor
                f_score[neighbor] = tentative_g_neighbor + h(graph, neighbor)

                heappush(open_set, (f_score[neighbor], neighbor))
                
    return None

def part_2(region_graphs, region_robots):
    res = 1
    for graph, robots in zip(region_graphs, region_robots):
        res *= a_star(graph, robots)

    return res 
                
######

TEST_RESULT_1 = 48384
TEST_RESULT_2 = 21 * 16 * 34

def test_part_1(graphs, robots):
    assert part_1(graphs, robots) == TEST_RESULT_1

def test_part_2(graphs, robots):
    assert part_2(graphs, robots) == TEST_RESULT_2

######

if __name__ == "__main__":
    test_graphs, test_goals, test_robots = parse_input("../inputs/test_input_10.txt")
    labeled_test_graphs = find_distances(test_graphs, test_goals)
    test_part_1(labeled_test_graphs, test_robots)
    test_part_2(labeled_test_graphs, test_robots)

    graphs, goals, robots = parse_input("../inputs/input_10.txt")
    labeled_graphs = find_distances(graphs, goals)
    p1_sol = part_1(labeled_graphs, robots)
    p2_sol = part_2(labeled_graphs, robots)

    print(f"Part 1 Solution: {p1_sol}")
    print(f"Part 2 Solution: {p2_sol}")