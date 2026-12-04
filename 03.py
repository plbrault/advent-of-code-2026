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

def check_for_aligned_square(top_left_coord, top_right_coord):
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

aligned_square_count = 0
for row_id in MAP.keys():
    trees_on_row = find_trees(row_id)
    for left_tree_id, left_tree in enumerate(trees_on_row):
        for right_tree_id, right_tree in enumerate(trees_on_row[left_tree_id + 1:]):
            if check_for_aligned_square(left_tree, right_tree):
                aligned_square_count += 1

print('Result (part 1):', aligned_square_count)

def compute_unaligned_tree_lines():
    all_trees = [find_trees(row_id) for row_id, _ in enumerate(MAP)]
    lines = []
    for first_row_id, first_row in enumerate(all_trees):
        for first_tree_id, first_tree in enumerate(first_row):
            for second_row_id, second_row in enumerate(all_trees[first_row_id + 1:]):
                for second_tree in second_row:
                    if second_tree[1] > first_tree[1]:
                        lines.append([first_tree, second_tree])
    return lines

def check_for_unaligned_square(tree_line):
    corner_1, corner_2 = tree_line
    row_diff = corner_2[0] - corner_1[0]
    col_diff = corner_2[1] - corner_1[1]
    corner_3 = corner_1[0] - col_diff, corner_1[1] + row_diff
    corner_4 = corner_2[0] - col_diff, corner_2[1] + row_diff
    if (
        corner_3[0] in MAP
        and corner_4[0] in MAP
        and corner_3[1] in MAP[corner_3[0]]
        and corner_4[1] in MAP[corner_4[0]]
        and corner_4[1] > corner_3[1]
    ):
        return MAP[corner_3[0]][corner_3[1]] == TREE and MAP[corner_4[0]][corner_4[1]] == TREE
    else:
        return False

unaligned_square_count = 0
for tree_line in compute_unaligned_tree_lines():
    if check_for_unaligned_square(tree_line):
        unaligned_square_count += 1

total_square_count = aligned_square_count + unaligned_square_count

print('Result (part 2):', total_square_count)