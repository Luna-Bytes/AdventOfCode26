import os
from collections import defaultdict


def run(ids: list, reversed: bool = True):
    dic: dict[int, int] = defaultdict(int)

    for id in ids:
        dic[id] += 1

    res = sorted(dic, key=dic.get, reverse=reversed)
    answer : int = res[0] * res[1] * res[2]
    return answer

def get_solution():
    print("Part 1:")
    ids: list[int] = [int(id) for id in open("input.txt", "r").readlines()]
    print(run(ids))
    print("Part 2:")
    print(run(ids, False))


if __name__ == "__main__":
    get_solution()
