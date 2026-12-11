from collections import defaultdict

pattern :str = "roygbv"

def generate_dict() -> dict[str, dict[str, int]]:
    d : dict[str, dict[str, int]] = defaultdict(dict)
    hehe : list[int] = [1, 2, 3, 4, 5, 6]
    for letter in pattern:
        hehe = hehe[-1:] + hehe[:-1]
        d[letter] = dict(zip(pattern, hehe))

    return d

def run(letters: str) -> int:
    total_distance : int = 0
    distances: dict[str, dict[str, int]] = generate_dict()
    last_letter : str = 'r'
    for letter in letters:
        total_distance += distances[last_letter][letter]
        last_letter = letter

    return total_distance

def run_part2(letters: str) -> int:
    total_distance : int = 0
    distances: dict[str, dict[str, int]] = generate_dict()
    last_letter : str = 'r'
    letters_count : dict[str, int] = defaultdict(int)
    for letter in pattern:
        letters_count[letter] = letters.count(letter)

    for i in enumerate(letters):
        next_letter : str = find_best_char_to_use(letters_count, last_letter, distances)
        letters_count[next_letter] -= 1
        total_distance += distances[last_letter][next_letter]
        last_letter = next_letter

    return total_distance


def find_best_char_to_use(counts: dict[str, int], current_letter :str, distances : dict[str, dict[str, int]]) -> str:
    sorted_distances = sorted(
        ((value, key) for key, value in distances[current_letter].items()),
        reverse=True,
    )
    for value, letter in sorted_distances:
        if counts[letter] > 0:
            return letter


def get_solution():
    print("Part 1:")
    letters : str = open("input.txt").read().strip()
    print(run(letters))
    print("Part 2:")
    print(run_part2(letters))


if __name__ == "__main__":
    get_solution()
