def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    grid = [["." for i in range(dim)] for i in range(dim)]

    for x, y in stars:
        if 0 <= x < dim and 0 <= y < dim:
            grid[x][y] = "*"

    return ["".join(i) for i in grid]






print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))  # Expected: ['*..', '.*.', '..*']
print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))  # Expected: ['.*.', '***', '.*.']
print(constellation_mapper([], 2))  # Expected: ['..', '..']
print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))  # Expected: ['*.', '.*']
print(constellation_mapper([(0, 0), (5, 5)], 3))  # Expected: ['*..', '...', '...']
print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))  # Expected: ['...', '***', '...']
