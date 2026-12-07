def parse_manual():
    with open('input.txt', 'r') as input_file:
        manual = []
        for row in input_file:
            light_str, connected_to_str = row.replace('\n', '').split('-')
            light = int(light_str)
            connected_to = [int(other_light_str) for other_light_str in connected_to_str.split(',')]
            manual.append([light, connected_to])
        return manual

def compute_connections(manual):
    connections = {}
    for light, connected_lights in manual:
        if light not in connections:
            connections[light] = set()
        for connected_light in connected_lights:
            connections[light].add(connected_light)
            if connected_light not in connections:
                connections[connected_light] = set()
            connections[connected_light].add(light)
    return connections

def find_edges(connections):
    return [light for light, connected_to in connections.items() if len(connected_to) < 4]

def remove_lights(connections, lights_to_remove):
    removal_set = set(lights_to_remove)
    for light, connected_set in connections.items():
        for light_to_remove in removal_set:
            connected_set.discard(light_to_remove)
    for light in removal_set:
        connections.pop(light)

def find_middle(manual):
    connections = compute_connections(manual)
    while len(connections) > 1:
        remove_lights(connections, find_edges(connections))
    return [key for key in connections.keys()][0]

print('Solution (Part 1):', find_middle(parse_manual()))
