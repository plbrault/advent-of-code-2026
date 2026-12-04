import itertools
from math import ceil
import re
import time

def parse_barcodes():
    with open('input.txt', 'r') as input_file:
        return [row.strip('\n') for row in input_file]

POSSIBLE_COLORS = list('roygbv')
WILDCARD = '?'

BARCODE_LIST = parse_barcodes()
MIN_BARCODE_LENGTH = min([len(barcode) for barcode in BARCODE_LIST])
MAX_BARCODE_LENGTH = max([len(barcode) for barcode in BARCODE_LIST])

def compute_possible_repetitions(length):
    return [''.join(pattern) for pattern in itertools.product(POSSIBLE_COLORS, repeat=length)]

def compute_possible_barcodes_for_length(length):
    barcodes_with_costs = []
    for combination_length in range(1, length + 1):
        for pattern in compute_possible_repetitions(combination_length):
            num_repetitions = ceil(length / combination_length)
            barcode = (pattern * num_repetitions)[:length]
            barcodes_with_costs.append((barcode, len(pattern)))
    return barcodes_with_costs

def compute_all_possible_barcodes():
    barcodes_with_costs = []
    for length in range(MIN_BARCODE_LENGTH, MAX_BARCODE_LENGTH + 1):
        barcodes_with_costs.extend(compute_possible_barcodes_for_length(length))
    barcodes_with_costs = sorted(barcodes_with_costs, key=lambda barcode : barcode[1])
    return barcodes_with_costs

def solve_part1():
    min_cost = 0
    candidates_with_costs = compute_all_possible_barcodes()
    for barcode in BARCODE_LIST:
        barcode_pattern = re.compile(barcode.replace(WILDCARD, '.'))
        for candidate, cost in candidates_with_costs:
            if barcode_pattern.fullmatch(candidate):
                min_cost += cost
                break
    return min_cost

def solve_part2():
    pass

start_time = time.time()
print('Solution (part 1):', solve_part1())
print('Part 1 runtime:', round(time.time() - start_time, 2), 'seconds')

start_time = time.time()
print('Solution (part 2):', solve_part2())
print('Part 2 runtime:', round(time.time() - start_time, 2), 'seconds')