from enum import Enum, auto

import z3
from z3 import *

class InstructionType(Enum):
    IS_AT = auto()
    IS_FROM = auto()
    IS_BETWEEN = auto()

def solve_part1():
    def parse_instructions() -> dict[str, tuple]:
        """
        Parsed Instruction formats:
        "A is at 10606,13707" becomes:
            'A': InstructionType.IS_AT, (10606, 13707)
        "B is +17,-161 from A" becomes:
            'B': InstructionType.IS_FROM, 'A', (17, -161)
        "SHOVEL is between F and C" becomes:
            'SHOVEL': InstructionType.IS_BETWEEN, 'F', 'C'
        """
        def parse_xy(point_str):
            return [int(coord_str) for coord_str in point_str.split(',')]
        with open('input.txt') as input_file:
            instructions = {}
            for instruction_str in input_file:
                instruction_str = instruction_str.replace('\n', '')
                if 'is at' in instruction_str:
                    location, point_str = instruction_str.split(' is at ')
                    x, y = parse_xy(point_str)
                    instructions[location] = (InstructionType.IS_AT, (x, y))
                elif 'from' in instruction_str:
                    left_location, from_str = instruction_str.split(' is ')
                    point_str, right_location = from_str.replace('+', '').split(' from ')
                    x, y = parse_xy(point_str)
                    instructions[left_location] = (InstructionType.IS_FROM, right_location, (x, y))
                elif 'between' in instruction_str:
                    location, is_between_str = instruction_str.split(' is between ')
                    left_location, right_location = is_between_str.split(' and ')
                    instructions[location] = (InstructionType.IS_BETWEEN, left_location, right_location)
            return instructions

    def find_location(instructions, location) -> tuple[int, int]:
        instruction = instructions[location]
        instruction_type = instruction[0]
        if instruction_type == InstructionType.IS_AT:
            return instruction[1]
        if instruction_type == InstructionType.IS_FROM:
            reference_location = instruction[1]
            x_delta, y_delta = instruction[2]
            reference_x, reference_y = find_location(instructions, reference_location)
            return reference_x + x_delta, reference_y + y_delta
        if instruction_type == InstructionType.IS_BETWEEN:
            left_location, right_location = instruction[1:]
            left_x, left_y = find_location(instructions, left_location)
            right_x, right_y = find_location(instructions, right_location)
            return int((left_x + right_x) / 2), int((left_y + right_y) / 2)
        return -1, -1

    print('Solution (Part 1):', find_location(parse_instructions(), 'SHOVEL'))

def solve_part2():
    def parse_instructions() -> list[tuple]:
        """
        Parsed Instruction formats:
        "A is at 10606,13707" becomes:
            ('A', InstructionType.IS_AT, (10606, 13707))
        "B is +17,-161 from A" becomes:
            ('B', InstructionType.IS_FROM, 'A', (17, -161))
        "SHOVEL is between F and C" becomes:
            ('SHOVEL', InstructionType.IS_BETWEEN, 'F', 'C')
        """
        def parse_xy(point_str):
            return [int(coord_str) for coord_str in point_str.split(',')]
        with open('input.txt') as input_file:
            instructions = []
            for instruction_str in input_file:
                instruction_str = instruction_str.replace('\n', '')
                if 'is at' in instruction_str:
                    location, point_str = instruction_str.split(' is at ')
                    x, y = parse_xy(point_str)
                    instructions.append((location, InstructionType.IS_AT, (x, y)))
                elif 'from' in instruction_str:
                    left_location, from_str = instruction_str.split(' is ')
                    point_str, right_location = from_str.replace('+', '').split(' from ')
                    x, y = parse_xy(point_str)
                    instructions.append((left_location, InstructionType.IS_FROM, right_location, (x, y)))
                elif 'between' in instruction_str:
                    location, is_between_str = instruction_str.split(' is between ')
                    left_location, right_location = is_between_str.split(' and ')
                    instructions.append((location, InstructionType.IS_BETWEEN, left_location, right_location))
            return instructions

    def find_x(instructions):
        solver = Solver()
        for instruction in instructions:
            location = instruction[0]
            instruction_type = instruction[1]
            if instruction_type == InstructionType.IS_AT:
                x, y = instruction[2]

                var_x = Real(location + '_x')
                var_y = Real(location + '_y')

                solver.add(var_x == x)
                solver.add(var_y == y)
            elif instruction_type == InstructionType.IS_FROM:
                reference_location = instruction[2]
                x_delta, y_delta = instruction[3]

                var_left_x = Real(location + '_x')
                var_left_y = Real(location + '_y')
                var_right_x = Real(reference_location + '_x')
                var_right_y = Real(reference_location + '_y')

                solver.add(var_left_x == (var_right_x + x_delta))
                solver.add(var_left_y == (var_right_y + y_delta))
            elif instruction_type == InstructionType.IS_BETWEEN:
                left_location, right_location = instruction[2:]

                var_x = Real(location + '_x')
                var_y = Real(location + '_y')
                var_left_x = Real(left_location + '_x')
                var_left_y = Real(left_location + '_y')
                var_right_x = Real(right_location + '_x')
                var_right_y = Real(right_location + '_y')

                solver.add(var_x == (var_left_x + var_right_x) / 2)
                solver.add(var_y == (var_left_y + var_right_y) / 2)

        assert solver.check() == z3.sat
        model = solver.model()

        var_x = Real('X_x')
        var_y = Real('X_y')
        return model.evaluate(var_x), model.evaluate(var_y)

    print('Solution (Part 2):', find_x(parse_instructions()))

solve_part1()
solve_part2()