import timeit

import networkx as nx
import matplotlib.pyplot as plt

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
    pass


def part2(G):
    pass


def main():
    data = get_data(year=2026, day=6)
    parsed = list(parse(data))
    G = make_network(parsed)
    nx.draw(G, node_color="lightblue", node_size=5)
    plt.show()
    print(G)
    print("Part 1:", timeit.timeit(lambda: print(part1(G)), number=1))
    print("Part 2:", timeit.timeit(lambda: print(part2(G)), number=1))


if __name__ == "__main__":
    main()
