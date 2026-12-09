from math import ceil

def parse_parameters():
    with open('input.txt', 'r') as input_file:
        rows = [row.replace('\n', '') for row in input_file]
        seed = rows[0].split(' ')[1]
        password_start = int(rows[1].split(' ')[2])
        password_length = int(rows[2].split(' ')[2])
        return seed, password_start, password_length

def solve_part1():
    seed, password_start, password_length = parse_parameters()
    extended_seed = seed
    step = 1
    while len(extended_seed) < password_start + password_length:
        extended_seed += ''.join([c for c in reversed(extended_seed[step - 1 : 2 * step - 1])])
        step += 1
    return extended_seed[password_start - 1 : password_start + password_length - 1]

def solve_part2():
    seed, password_start, password_length = parse_parameters()
    password_start += 100000000000000

    def get_step(pos):
        """
        Equation:
            y = L + x(x + 1)/2
        Where:
            y = position of a character
            x = the step that added that character
            L = length of the seed
        Solve for X using the quadratic formula.
        """
        d = (1 + 8 * (pos - len(seed))) ** 0.5
        x = (d - 1) / 2
        return ceil(x)

    def get_idx_within_step(step, pos):
        return int(pos - step * (step + 1) / 2)

    def get_previous_pos(pos):
        step = get_step(pos)
        return int(len(seed) + 2 * step - step - 1 - 1 - get_idx_within_step(step, pos))

    def get_origin_pos(pos):
        while pos >= len(seed):
            pos = get_previous_pos(pos)
        return pos

    password = ''.join([
        seed[get_origin_pos(pos)]
        for pos in range(password_start, password_start + password_length)
    ])
    return password

print('Solution (Part 1):', solve_part1())
print('Solution (Part 2):', solve_part2())