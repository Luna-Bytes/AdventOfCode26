from day2 import run, run_part2

def test():
    assert run("roygbv") == 11
    assert run("vbgyor") == 30
    assert run("vvvvvv") == 35

    assert run_part2("vrvbvg") == 33
    assert run_part2("groovyyoyo") == 55
    assert run_part2("roygbvroygbvroygbv") == 103