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
    return distances

def parse_program():
    with open('input.txt', 'r') as input_file:
        return list(input_file.read())

WAYPOINTS = list('roygbv')
DISTANCES = compute_distances(WAYPOINTS)

program = parse_program()

total_distance = 0
previous_waypoint = 'r'
for next_waypoint in program:
    print(next_waypoint, DISTANCES[previous_waypoint][next_waypoint])
    total_distance += DISTANCES[previous_waypoint][next_waypoint]
    previous_waypoint = next_waypoint

print('Result (part 1):', total_distance)