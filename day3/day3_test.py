from pathlib import Path

from day3 import run

maps_1 = [
    [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#",
    ],
    [
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        ".....",
    ],
    [
        ".....",
        ".....",
        ".##..",
        ".##..",
        ".....",
    ],
    [
        "#.###",
        ".##.#",
        "##.##",
        ".#.#.",
        ".##.#",
    ],
]

maps_2 = [
    [
        "#..#",
        ".##.",
        ".##.",
        "#..#",
    ],
    [
        "#...#",
        ".....",
        "..#.#",
        ".....",
        "#.#.#",
    ],
    [
        "#...#..",
        ".......",
        "..#...#",
        ".......",
        "#...#..",
        ".......",
        "..#...#",
    ],
    [
        ".##..",
        ".##.#",
        ".....",
        "#.##.",
        "..##.",
    ],
]

map_5 = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#",
]

map_30 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####",
]

def test_part1():
    # Part 1
    for map in maps_1:
        map = [[c for c in r] for r in map]
        assert run(map) == 1
    for map in maps_2:
        map = [[c for c in r] for r in map]
        assert run(map) == 2

    map5 = [[c for c in r] for r in map_5]
    assert run(map5) == 5

    map30 = [[c for c in r] for r in map_30]
    assert run(map30) == 30


def test_part2():
    def assert_for(file: Path, number):
        maps = file.read_text().split("\n\n")
        for map in maps:
            map = [[c for c in r] for r in map.splitlines()]
            assert run(map, True) == number
    prefix = "day3/"
    assert_for(Path(prefix + "maps/1s.txt"),1)
    assert_for(Path(prefix + "maps/5.txt"),5)
    assert_for(Path(prefix + "maps/6s.txt"),6)
    assert_for(Path(prefix + "maps/196.txt"),196)