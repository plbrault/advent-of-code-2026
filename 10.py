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

class Solver(AStar):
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

def find_on_map(map, searched_value):
    result = []
    for i, row in enumerate(map):
        for j, value in enumerate(row):
            if value == searched_value:
                result.append((i, j))
    return result

def solve_part1(maps):
    result = 1
    for map in maps:
        solver = Solver(map)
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

MAPS = parse_maps()

print('Solution (Part 1):', solve_part1(MAPS))