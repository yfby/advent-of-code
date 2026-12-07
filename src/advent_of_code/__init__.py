from . import puzzle


def main() -> None:
    get_day1_solution()


from collections import Counter


def get_day1_solution() -> None:
    input_data = puzzle.get_day1_input()
    counts = Counter(map(int, input_data))

    # Count top 3 most common numbers
    top_3 = counts.most_common(3)

    # Multiply the top 3 numbers together
    s1 = top_3[0][0] * top_3[1][0] * top_3[2][0]

    print("Day 1")
    print("#First Part")
    print(f"solution: {s1}")

    # Get least 3 common numbers
    top_3_least = counts.most_common()[:-4:-1]
    s2 = top_3_least[0][0] * top_3_least[1][0] * top_3_least[2][0]
    print("#Second Part")
    print(f"solution: {s2}")
