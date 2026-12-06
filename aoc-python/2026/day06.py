import timeit
from typing import Any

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


def get_corners(G) -> list[Any]:
    return [node for node, degree in G.degree() if degree == 2]


def manhattan_distance(coord1, coord2):
    return abs(coord1[0] - coord2[0]) + abs(coord1[1] - coord2[1])


def part1(G):
    corners = get_corners(G)
    distances = set(nx.single_source_shortest_path_length(G, corners[0]).items())
    for corner in corners:
        distances = distances.intersection(nx.single_source_shortest_path_length(G, corner).items())
    return list(distances)[0][0]


def make_transform(target, source):
    """Return a function mapping 2D points in source coordinates to target coordinates."""
    if len(target) != 3 or len(source) != 3:
        raise ValueError("Provide exactly three corresponding points")

    (x1, y1), (x2, y2), (x3, y3) = source
    (u1, v1), (u2, v2), (u3, v3) = target

    dx2, dy2 = x2 - x1, y2 - y1
    dx3, dy3 = x3 - x1, y3 - y1
    det = dx2 * dy3 - dx3 * dy2
    if det == 0:
        raise ValueError("Source points must not be collinear")

    # This is an affine transformation
    # [u, v] = [x, y, 1] @ M
    def transform(point):
        x, y = point
        dx, dy = x - x1, y - y1
        alpha = (dx * dy3 - dx3 * dy) / det
        beta = (dx2 * dy - dx * dy2) / det

        u = u1 + alpha * (u2 - u1) + beta * (u3 - u1)
        v = v1 + alpha * (v2 - v1) + beta * (v3 - v1)
        return round(u), round(v)

    return transform


def part2(G):
    corners = get_corners(G)
    a = corners[0]

    dist_a = dict(nx.single_source_shortest_path_length(G, a))
    opposite = max(corners, key=lambda node: dist_a[node])
    b, c = [node for node in corners if node != a and node != opposite]

    dist_b = dict(nx.single_source_shortest_path_length(G, b))
    dist_c = dict(nx.single_source_shortest_path_length(G, c))
    side = dist_a[b]

    coords = {
        node: (
            (dist_a[node] + dist_b[node] - side) // 2,
            (dist_a[node] + dist_c[node] - side) // 2,
        )
        for node in G
    }

    transformation_coords = ((47,30), (29,59), (56,35))
    my_coords = [coords[str(i+1)] for i in range(3)]
    transform = make_transform(transformation_coords, my_coords)
    coords_2026 = transform(coords['2026'])
    return f"{coords_2026[0]},{coords_2026[1]}"


def main():
    data = get_data(year=2026, day=6)
    parsed = list(parse(data))
    G = make_network(parsed)
    print("Part 1:", timeit.timeit(lambda: print(part1(G)), number=1))
    print("Part 2:", timeit.timeit(lambda: print(part2(G)), number=1))


if __name__ == "__main__":
    main()
