from astar import AStar
from math import sqrt

def parse_maps():
    with open('input.txt', 'r') as input_file:
        current_map = []
        maps = []
        for row in input_file:
            if row == '\n':
                maps.append(current_map)
                current_map = []
            else:
                current_map.append(list(row.replace('\n', '')))
        if current_map:
            maps.append(current_map)
        return maps

PATH = '.'
CRYSTAL = '#'
ROBOT = '@'
SHELTER = 'S'

class Part1Solver(AStar):
    """
    A node is a tuple of (row, col).
    """

    def __init__(self, map):
        self.map = map
        self.num_rows = len(map)
        self.num_cols = len(map[0])

    def neighbors(self, node):
        neighbors = []
        row, col = node
        up = (row -1, col)
        down = (row + 1, col)
        left = (row, col - 1)
        right = (row, col + 1)
        if up[0] >= 0 and self.map[up[0]][up[1]] in (PATH, SHELTER):
            neighbors.append(up)
        if down[0] < self.num_rows and self.map[down[0]][down[1]] in (PATH, SHELTER):
            neighbors.append(down)
        if left[1] >= 0 and self.map[left[0]][left[1]] in (PATH, SHELTER):
            neighbors.append(left)
        if right[1] < self.num_cols and self.map[right[0]][right[1]] in (PATH, SHELTER):
            neighbors.append(right)
        return neighbors

    def distance_between(self, n1, n2) -> float:
        return 1

    def heuristic_cost_estimate(self, current, goal):
        return sqrt((current[0] - goal[0]) ** 2 + (current[1] - goal[1]) ** 2)

    def is_goal_reached(self, current, goal) -> bool:
        return current == goal

class Part2Solver(AStar):
    """
    A node is a tuple of tuples of (row, col). The size of the node is the number of robots on the map.
    """

    def __init__(self, map):
        self.map = map
        self.num_rows = len(map)
        self.num_cols = len(map[0])
        self.distances_to_nearest_shelter = find_distances_to_nearest_shelter(map)

    def neighbors(self, node):
        neighbors = []

        for row_delta, col_delta in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            new_positions = []
            for row, col in node:
                new_row, new_col = row + row_delta, col + col_delta
                if (
                    new_row < 0 or new_row >= len(self.map) or new_col < 0 or new_col >= len(self.map[0])
                ):
                    new_positions.append((row, col))
                elif self.map[new_row][new_col] in (PATH, SHELTER, ROBOT):
                    new_positions.append((new_row, new_col))
                else:
                    new_positions.append((row, col))
            neighbors.append(tuple(new_positions))
        return tuple(neighbors)

    def distance_between(self, n1, n2) -> float:
        return 1

    def heuristic_cost_estimate(self, current, goal):
        return max(
            self.distances_to_nearest_shelter[pos]
            for pos in current
        )

    def is_goal_reached(self, current, goal) -> bool:
        return all([pos in goal for pos in current])

def find_on_map(map, searched_value):
    result = []
    for i, row in enumerate(map):
        for j, value in enumerate(row):
            if value == searched_value:
                result.append((i, j))
    return result

def find_distances_to_nearest_shelter(map):
    distances = {}
    for shelter in find_on_map(map, SHELTER):
        shelter_distances = {shelter: 0}
        tiles_to_visit = [shelter]
        while tiles_to_visit:
            row, col = tiles_to_visit.pop(0)
            for row_delta, col_delta in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
                neighbor = (row + row_delta, col + col_delta)
                if (
                    neighbor[0] < 0 or neighbor[0] >= len(map)
                    or neighbor[1] < 0 or neighbor[1] >= len(map[0])
                ):
                    continue
                if map[neighbor[0]][neighbor[1]] not in (PATH, SHELTER, ROBOT):
                    continue
                if neighbor in shelter_distances:
                    continue
                shelter_distances[neighbor] = shelter_distances[(row, col)] + 1
                tiles_to_visit.append(neighbor)
        for tile, distance in shelter_distances.items():
            if tile not in distances or distance < distances[tile]:
                distances[tile] = distance
    return distances

def solve_part1(maps):
    result = 1
    for map in maps:
        solver = Part1Solver(map)
        robots = find_on_map(map, ROBOT)
        shelters = find_on_map(map, SHELTER)

        instruction_count = 0
        for robot in robots:
            possible_solutions = []
            for shelter in shelters:
                shortest_path = solver.astar(robot, shelter)
                if shortest_path:
                    possible_solutions.append([node for node in shortest_path])
            shortest_solution_id = 0
            for solution_id, solution in enumerate(possible_solutions):
                if len(possible_solutions[solution_id]) < len(possible_solutions[shortest_solution_id]):
                    shortest_solution_id = solution_id
            solution = possible_solutions[shortest_solution_id]
            instruction_count += len(solution) - 1
            map[robot[0]][robot[1]] = PATH
            map[solution[-1][0]][solution[-1][1]] = ROBOT
        result *= instruction_count
    return result

def solve_part2(maps):
    result = 1
    for map in maps:
        solver = Part2Solver(map)
        robots = find_on_map(map, ROBOT)
        shelters = find_on_map(map, SHELTER)

        shortest_path = solver.astar(tuple(robots), tuple(shelters))
        if not shortest_path:
            raise ValueError('A region has no solution.')
        instruction_count = len([node for node in shortest_path]) - 1
        result *= instruction_count
    return result

print('Solution (Part 1):', solve_part1(parse_maps()))
print('Solution (Part 2):', solve_part2(parse_maps()))