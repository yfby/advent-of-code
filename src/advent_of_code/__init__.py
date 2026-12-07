from . import puzzle


def main() -> None:
    get_day1_solution()


from collections import Counter


def get_day1_solution() -> None:
    result = 0
    input_data = puzzle.get_day1_input()
    counts = Counter(map(int, input_data))

    # Count top 3 most common numbers
    top_3 = counts.most_common(3)

    # Multiply the top 3 numbers together
    result = top_3[0][0] * top_3[1][0] * top_3[2][0]

    print(f"Day 1 solution: {result}")
