def parse_parameters():
    with open('input.txt', 'r') as input_file:
        rows = [row.replace('\n', '') for row in input_file]
        seed = rows[0].split(' ')[1]
        password_start = int(rows[1].split(' ')[2])
        password_length = int(rows[2].split(' ')[2])
        return seed, password_start, password_length

SEED, PASSWORD_START, PASSWORD_LENGTH = parse_parameters()

def find_password():
    extended_seed = SEED
    step = 1
    while len(extended_seed) < PASSWORD_START + PASSWORD_LENGTH:
        extended_seed += ''.join([c for c in reversed(extended_seed[step - 1 : 2 * step - 1])])
        step += 1
    return extended_seed[PASSWORD_START - 1 : PASSWORD_START + PASSWORD_LENGTH - 1]

print('Solution (Part 1):', find_password())