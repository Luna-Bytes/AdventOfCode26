
def run(tree_map: list[list[str]], with_angle: bool = False) -> int:
    new_tree_map: list[list[bool]] = [[x == "#" for x in y] for y in tree_map]
    total_squares: int = 0
    for y, row in enumerate(new_tree_map):
        for x, space in enumerate(row):
            if not with_angle:
                total_squares += count_squares_at_position((y, x), new_tree_map) if space else 0
            else:
                total_squares += count_squares_at_position_allow_rotation((y, x), new_tree_map)
    return total_squares


def count_squares_at_position(position: tuple[int, int], tree_map: list[list[bool]]) -> int:
    if not tree_map[position[0]][position[1]]:
        return 0

    max_x = len(tree_map[0]) -1
    max_y = len(tree_map) -1

    y = position[0]
    x = position[1]

    total = 0
    for offset in range(1, min(max_x - x, max_y -y) + 1):
        if tree_map[y + offset][x] and tree_map[y][x+offset] and tree_map[y + offset][x + offset]:
            total += 1

    return total

def count_squares_at_position_allow_rotation(position: tuple[int, int], tree_map: list[list[bool]]) -> int:
    max_x = len(tree_map[0]) -1
    max_y = len(tree_map) -1

    y = position[0]
    x = position[1]

    total = 0
    for offset in range(1, min(max_x - x, max_y -y) + 1):
        for angle in range(offset):
            if tree_map[y][x+angle] and tree_map[y + offset - angle][x] and tree_map[y+ angle][x+offset] and tree_map[y + offset][x + offset - angle]:
                total += 1

    return total

def get_solution():
    map = [[c for c in r] for r in open("input.txt").readlines()]
    print("Part 1:")
    print(run(map))
    print("Part 2:")
    print(run(map, with_angle=True))

if __name__ == "__main__":
    get_solution()