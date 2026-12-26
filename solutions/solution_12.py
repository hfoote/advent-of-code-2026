from collections import deque
from heapq import heappush, heappop

GRID_DIRECTIONS = {"d": (1, 0), "u": (-1, 0), "r": (0, 1), "l": (0, -1)}
ROOM_DIRECTIONS = {
    "u": ["l", "r", "d"], 
    "d": ["l", "r", "u"], 
    "l": ["u", "r", "d"], 
    "r": ["u", "d", "l"]
}
NEXT_ROOM = {"u": "d", "l": "r", "d": "u", "r": "l"}
SIDE_LOCATIONS = {"l": (0.5, 0), "u": (0, 0.5), "d": (1, 0.5), "r": (0.5, 1)}

def parse_input(filename):
    rec_rooms = {}
    mun_rooms = {}
    with open(filename, 'r') as f:
        rooms = f.read().split("\n\n\n")

    for room in rooms:
        id, rec, mun = room.split("\n\n")
        rec_rooms[id[-3]] = [list(l) for l in rec.split("\n")]
        mun_rooms[id[-3]] = [list(l) for l in mun.split("\n")]

    return rec_rooms, mun_rooms

def mundane_bfs(room, start, goal):
    """Uses bfs to get the cost of moving from the start edge to the goal edge in 
    a mundane layout. Returns -1 if no path is found."""
    n = len(room)
    m = len(room[0])

    start_at = tuple(
        [int(l * s) for l, s in zip((n - 1, m - 1), SIDE_LOCATIONS[start])]
    )
    target = tuple([int(l * s) for l, s in zip((n - 1, m - 1), SIDE_LOCATIONS[goal])])

    queue = deque([(start_at, 0)])
    seen = {start_at}

    while queue:
        current = queue.popleft()

        if current[0] == target:
            return current[1] + 1 # add one more step for exiting the room

        for direction, move in GRID_DIRECTIONS.items():
            i, j = [x + d for x, d in zip(current[0], move)]
            neighbor = (i, j)

            if neighbor not in seen and 0 <= i < n and 0 <= j < m and room[i][j] == ".":
                queue.append((neighbor, current[1] + 1))
                seen.add(neighbor)

    return -1

def generate_room_costs(rooms, mode="mundane", room_costs=None):
    """Generates a nested dict that stores the cost of moving between each pair of sides
    in a room."""
    mun_graphs = {}
    for id, room in rooms.items():
        room_cost = {}
        for start, goals in ROOM_DIRECTIONS.items():
            if mode == "mundane":
                room_cost[start] = {goal: 
                                    mundane_bfs(room, start, goal) 
                                    for goal in goals}
            elif mode == "recursive":
                room_cost[start] = {goal: 
                                    recursive_dijkstra(room, room_costs, start, goal) 
                                    for goal in goals}
        mun_graphs[id] = room_cost

    return mun_graphs

def recursive_dijkstra(room, cost, start, goal):
    """Uses Dijkstra's algorithm to generate the shortest paths through a recursive 
    room, given a graph of the component rooms's weights"""

    n = len(room)
    m = len(room[0])

    start_at = tuple(
        [int(l * s) for l, s in zip((n - 1, m - 1), SIDE_LOCATIONS[start])]
    )
    target = tuple([int(l * s) for l, s in zip((n - 1, m - 1), SIDE_LOCATIONS[goal])])
    
    path_lengths = {(start_at, start): 0}

    heap = []
    heappush(heap, (0, (start_at, start)))

    while heap:
        cur_cost, current = heappop(heap)
        cur_coords, cur_side = current
        cur_type = room[cur_coords[0]][cur_coords[1]]

        for direction in ROOM_DIRECTIONS[cur_side]:
            step_cost = cost[cur_type][cur_side][direction]
            if step_cost > -1:
                move = GRID_DIRECTIONS[direction]
                i, j = [x + d for x, d in zip(cur_coords, move)]
                neighbor_side = NEXT_ROOM[direction]

                if (i,j) == target:
                    neighbor_type = room[i][j]
                    goal_cost = cost[neighbor_type][neighbor_side][goal]
                    if goal_cost > -1:
                        return cur_cost + step_cost + goal_cost
                
                neighbor = ((i, j), neighbor_side)
            
                tentative_cost = cur_cost + step_cost
                prev_cost = path_lengths.get(neighbor, float("inf"))
                if tentative_cost < prev_cost and 0 <= i < n and 0 <= j < m:
                    path_lengths[neighbor] = tentative_cost
                    heappush(heap, (tentative_cost, neighbor))
            
    return -1

def part_1(rec_rooms, mun_rooms, n_exp=8):

    # get mundane costs
    room_costs = generate_room_costs(mun_rooms)

    # perform n_exp recursive expansions
    for exp in range(n_exp):
        room_costs = generate_room_costs(
            rec_rooms, 
            mode="recursive", 
            room_costs=room_costs
        )
    
    # after the last expansion, we need only the cost of T from left to right,
    # so we subtract the step that would enter the next room
    return recursive_dijkstra(rec_rooms["T"], room_costs, "l", "r") - 1

######

TEST_RESULT_1 = [40, 19472200]

def test_part_1(rec_rooms, mun_rooms):
    for n_exp, res in zip([0, 8], TEST_RESULT_1):
        assert part_1(rec_rooms, mun_rooms, n_exp=n_exp) == res

######

if __name__ == "__main__":
    test_rec_rooms, test_mun_rooms = parse_input("../inputs/test_input_12.txt")
    test_part_1(test_rec_rooms, test_mun_rooms)

    rec_rooms, mun_rooms = parse_input("../inputs/input_12.txt")
    p1_sol = part_1(rec_rooms, mun_rooms)

    print(f"Part 1 Solution: {p1_sol}")