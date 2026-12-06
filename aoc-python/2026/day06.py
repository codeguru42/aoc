import timeit

import networkx as nx
from aocd import get_data


def parse(data):
    for line in data.splitlines():
        light, lights = line.split("-")
        yield light, lights.split(",")


def make_network(lights):
    G = nx.Graph()
    for light, neighbors in lights:
        G.add_node(light)
        for neighbor in neighbors:
            G.add_node(neighbor)
            G.add_edge(light, neighbor)
    return G


def part1(G):
    corners = [node for node, degree in G.degree() if degree == 2]
    distances = set(nx.single_source_shortest_path_length(G, corners[0]).items())
    for corner in corners:
        distances = distances.intersection(nx.single_source_shortest_path_length(G, corner).items())
    return list(distances)[0][0]


def manhattan_distance(coord1, coord2):
    return abs(coord1[0] - coord2[0]) + abs(coord1[1] - coord2[1])


def part2(G):
    coords = ((47,30), (29,59), (56,35))
    distance = nx.shortest_path_length(G, source='1', target='2')
    print(distance)
    print(manhattan_distance(coords[0], coords[1]))
    distance = nx.shortest_path_length(G, source='1', target='3')
    print(distance)
    print(manhattan_distance(coords[0], coords[2]))
    distance = nx.shortest_path_length(G, source='2', target='3')
    print(distance)
    print(manhattan_distance(coords[1], coords[2]))

def main():
    data = get_data(year=2026, day=6)
    parsed = list(parse(data))
    G = make_network(parsed)
    print(G)
    print("Part 1:", timeit.timeit(lambda: print(part1(G)), number=1))
    print("Part 2:", timeit.timeit(lambda: print(part2(G)), number=1))


if __name__ == "__main__":
    main()
