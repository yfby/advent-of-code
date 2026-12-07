from . import puzzle


def main() -> None:
    get_day2_solution()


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


def get_day2_solution() -> None:
    input_data = puzzle.get_day2_input()

    colors = "roygbv"

    # Robot always starts at the first occurrence of "r" in the input data
    robot_index = 0

    total = 0

    for ch in input_data.strip():
        color_value = colors.index(ch)
        total += (color_value - robot_index - 1) % 6 + 1
        robot_index = color_value

    s1 = total

    print("Day 2")
    print("#First Part")
    print(f"solution: {s1}")

    left = Counter(input_data.strip())

    robot_index = 0

    total = 0

    while sum(left.values()) > 0:

        def dist(c) -> int:
            return int((colors.index(c) - robot_index - 1) % 6 + 1)

        # WTF?!!!!!
        best = max((c for c in left if left[c] > 0), key=dist)

        total += dist(best)
        robot_index = colors.index(best)
        left[best] -= 1

    print(total)
