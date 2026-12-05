import itertools
from math import ceil
import re
import time

def parse_barcodes():
    with open('input.txt', 'r') as input_file:
        return [row.strip('\n') for row in input_file]

BARCODE_LIST = parse_barcodes()
WILDCARD = '?'

def solve_for_barcode(barcode):
    for candidate_length in range(1, len(barcode)):
        candidate = barcode[:candidate_length]
        candidate_rejected = False
        for barcode_idx, val in enumerate(barcode[candidate_length:]):
            candidate_idx = barcode_idx % candidate_length
            if candidate[candidate_idx] == WILDCARD and val == WILDCARD:
                continue
            if candidate[candidate_idx] != WILDCARD and val == WILDCARD:
                continue
            if candidate[candidate_idx] == WILDCARD and val != WILDCARD:
                candidate = candidate[:candidate_idx] + val + candidate[candidate_idx + 1:]
                continue
            if candidate[candidate_idx] != val:
                candidate_rejected = True
                break
        if not candidate_rejected:
            return len(candidate)
    return len(barcode)

def solve_part1():
    return sum([solve_for_barcode(barcode) for barcode in BARCODE_LIST])

def solve_part2():
    return solve_for_barcode(''.join(BARCODE_LIST))

start_time = time.time()
print('Solution (part 1):', solve_part1())
print('Part 1 runtime:', round(time.time() - start_time, 2), 'seconds')

start_time = time.time()
print('Solution (part 2):', solve_part2())
print('Part 2 runtime:', round(time.time() - start_time, 2), 'seconds')