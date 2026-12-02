def parse_thing_ids():
    with open('input.txt', 'r') as input_file:
        thing_ids = [int(thing_id) for thing_id in input_file]
        return thing_ids

thing_ids = parse_thing_ids()
thing_counts = {thing_id: thing_ids.count(thing_id) for thing_id in thing_ids}
sorted_thing_counts = {
    thing_id: thing_count
    for thing_id, thing_count
        in sorted(thing_counts.items(), key=lambda item: item[1], reverse=True)}
sorted_thing_ids = [thing_id for thing_id in sorted_thing_counts.keys()]

result_part_1 = sorted_thing_ids[0] * sorted_thing_ids[1] * sorted_thing_ids[2]
result_part_2 = sorted_thing_ids[-1] * sorted_thing_ids[-2] * sorted_thing_ids[-3]

print('Result (part 1):', result_part_1)
print('Result (part 2):', result_part_2)
