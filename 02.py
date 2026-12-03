from collections import Counter

def compute_distances(waypoints):
    distances = {waypoint: {
            other_waypoint: 0 for other_waypoint in waypoints
        }
        for waypoint in waypoints
    }
    for i, waypoint in enumerate(waypoints):
        waypoints_before = waypoints[:i]
        waypoints_after = waypoints[i + 1:]
        for other_waypoint in waypoints:
            if other_waypoint == waypoint:
                distances[waypoint][other_waypoint] = len(waypoints)
            elif other_waypoint in waypoints_after:
                distances[waypoint][other_waypoint] = waypoints_after.index(other_waypoint) + 1
            else:
                distances[waypoint][other_waypoint] = len(waypoints_after) + waypoints_before.index(other_waypoint) + 1
    for waypoint, distances_from_waypoint in distances.items():
        sorted_distances_from_waypoint = {
            k : v for k, v in sorted(distances_from_waypoint.items(),
                                     key=lambda item: item[1], reverse=True)
        }
        distances[waypoint] = sorted_distances_from_waypoint
    return distances

def parse_program():
    with open('input.txt', 'r') as input_file:
        return list(input_file.read())

WAYPOINTS = list('roygbv')
DISTANCES = compute_distances(WAYPOINTS)

program = parse_program()

total_distance = 0
previous_waypoint = WAYPOINTS[0]
for next_waypoint in program:
    total_distance += DISTANCES[previous_waypoint][next_waypoint]
    previous_waypoint = next_waypoint

print('Result (part 1):', total_distance)

remaining_program_waypoints = Counter(program)
total_distance = 0
previous_waypoint = WAYPOINTS[0]
while sum(remaining_program_waypoints.values()) > 0:
    for candidate_next_waypoint in DISTANCES[previous_waypoint]:
        if remaining_program_waypoints[candidate_next_waypoint] > 0:
            next_waypoint = candidate_next_waypoint
            total_distance += DISTANCES[previous_waypoint][next_waypoint]
            remaining_program_waypoints[next_waypoint] -= 1
            previous_waypoint = next_waypoint
            break

print('Result (part 2):', total_distance)
