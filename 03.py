TREE = '#'
GROUND = '.'

def parse_map():
    with open('input.txt', 'r') as input_file:
        the_map = {
            i: {
                j: val for j, val in enumerate(row) if val != '\n'
            } for i, row in enumerate(input_file)
        }
        return the_map

MAP = parse_map()

def find_trees(row_id):
    tree_coords = []
    for col_id, val in MAP[row_id].items():
        if val == TREE:
            tree_coords.append((row_id, col_id))
    return tree_coords

def check_for_square(top_left_coord, top_right_coord):
    side = top_right_coord[1] - top_left_coord[1]
    bottom_left_coord = (top_left_coord[0] + side, top_left_coord[1])
    bottom_right_coord = (top_right_coord[0] + side, top_right_coord[1])
    if (
        bottom_left_coord[0] in MAP
        and bottom_left_coord[1] in MAP[bottom_left_coord[0]]
        and bottom_right_coord[1] in MAP[bottom_right_coord[0]]
    ):
        return (
            MAP[bottom_left_coord[0]][bottom_left_coord[1]] == TREE
            and MAP[bottom_right_coord[0]][bottom_right_coord[1]] == TREE
        )
    else:
        return False

square_count = 0
for row_id in MAP.keys():
    trees_on_row = find_trees(row_id)
    for left_tree_id, left_tree in enumerate(trees_on_row):
        for right_tree_id, right_tree in enumerate(trees_on_row[left_tree_id + 1:]):
            if check_for_square(left_tree, right_tree):
                square_count += 1

print('Result (part 1):', square_count)