from solution import run


def test():
    test_input: list[int] = [int(id) for id in open("day1/test.txt", "r").readlines()]
    #assert run(test_input) == 186276