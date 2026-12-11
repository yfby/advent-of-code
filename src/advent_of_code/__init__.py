from . import puzzle


def main() -> None:
    get_day7_solution()


import re
from collections import Counter, deque
from math import isqrt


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

    s2 = total

    print("#Second Part")
    print(f"solution: {s2}")


def get_day3_solution() -> None:
    input_data = puzzle.get_day3_input()

    # Columns containing a tree for each row.
    trees = [{x for x, tile in enumerate(row) if tile == "#"} for row in input_data]

    square_count = 0

    # A square is defined by its top row y1, bottom row y2, and left column x.
    # For it to be a square (not a rectangle), the horizontal side must equal
    # the vertical side: right column = x + (y2 - y1).
    for y1 in range(len(trees)):
        for y2 in range(y1 + 1, len(trees)):
            size = y2 - y1
            # Columns that have a tree in both the top and bottom rows.
            common_columns = trees[y1] & trees[y2]

            for x in common_columns:
                if x + size in common_columns:
                    square_count += 1

    print("Day 3")
    print("#First Part")
    print(f"solution: {square_count}")

    # For part two, any pair of trees can be the endpoints of one side of a
    # square. Rotating that side vector 90 degrees gives the other two corners.
    tree_points = {
        (x, y)
        for y, row in enumerate(input_data)
        for x, tile in enumerate(row)
        if tile == "#"
    }

    rotated_square_count = 0

    for ax, ay in tree_points:
        for bx, by in tree_points:
            if (ax, ay) == (bx, by):
                continue

            dx = bx - ax
            dy = by - ay

            # Rotate the side vector (dx, dy) by 90 degrees to find the corners.
            cx = bx - dy
            cy = by + dx
            px = ax - dy
            py = ay + dx

            if (cx, cy) in tree_points and (px, py) in tree_points:
                rotated_square_count += 1

    # Each square is found once for each of its four sides.
    rotated_square_count //= 4

    print("#Second Part")
    print(f"solution: {rotated_square_count}")


def get_day4_solution() -> None:
    input_data = puzzle.get_day4_input()

    s1 = 0

    for barcode in input_data:
        n = len(barcode)
        min_instructions = n
        for p in range(1, n + 1):
            slots: list[str | None] = [None] * p
            ok = True
            for i, c in enumerate(barcode):
                if c == "?":
                    continue
                j = i % p
                if slots[j] is None:
                    slots[j] = c
                elif slots[j] != c:
                    ok = False
                    break
            if ok:
                min_instructions = p
                break
        s1 += min_instructions

    print("Day 4")
    print("#First Part")
    print(f"solution: {s1}")
    print(f"solution: {s1}")

    s2 = 0

    barcode = "".join(input_data)
    n = len(barcode)
    min_instructions = n
    for p in range(1, n + 1):
        slots: list[str | None] = [None] * p
        ok = True
        for i, c in enumerate(barcode):
            if c == "?":
                continue
            j = i % p
            if slots[j] is None:
                slots[j] = c
            elif slots[j] != c:
                ok = False
                break
        if ok:
            s2 = min_instructions = p
            break
    s2 = min_instructions
    print("#Second Part")
    print(f"solution: {s2}")


def get_day5_solution() -> None:
    buttons = puzzle.get_day5_input().split()

    def press(value: int, button: str, max_value: int | None = None) -> int:
        if button == "[oct]":
            result = int(f"{value:o}")
        elif button == "[bksp]":
            result = value // 10 if value >= 10 else 0
        elif button.startswith("[*"):
            result = value * int(button[2:-1])
        elif button.startswith("[/"):
            result = value // int(button[2:-1])
        elif "->" in button:
            old, new = button[1:-1].split("->")
            result = int(str(value).replace(old, new))
        else:
            digit = button[1:-1]
            result = int(digit) if value == 0 else int(str(value) + digit)

        if max_value is not None and result > max_value:
            return value
        return result

    reachable = {0}
    frontier = {0}

    for _ in range(3):
        frontier = {
            press(value, button) for value in frontier for button in buttons
        }
        reachable |= frontier

    print("Day 5")
    print("#First Part")
    print(f"solution: {sum(reachable)}")

    reachable = {0}
    stack = [0]

    while stack:
        value = stack.pop()
        for button in buttons:
            next_value = press(value, button, 9999)
            if next_value not in reachable:
                reachable.add(next_value)
                stack.append(next_value)

    print("#Second Part")
    print(f"solution: {sum(reachable)}")


def get_day6_solution() -> None:
    input_data = puzzle.get_day6_input()

    graph: dict[int, set[int]] = {}

    for line in input_data:
        light, connections = line.split("-", 1)
        light_id = int(light)
        graph.setdefault(light_id, set())

        for connection in connections.split(","):
            other_id = int(connection)
            graph.setdefault(other_id, set())
            graph[light_id].add(other_id)
            graph[other_id].add(light_id)

    def distances(start: int) -> dict[int, int]:
        result = {start: 0}
        queue = deque([start])

        while queue:
            current = queue.popleft()
            for neighbor in graph[current]:
                if neighbor not in result:
                    result[neighbor] = result[current] + 1
                    queue.append(neighbor)

        return result

    # The lights form an n by n grid, so the middle is at ((n - 1) // 2) twice.
    size = isqrt(len(graph))
    coordinates: dict[int, tuple[int, int]] = {}

    if size == 1:
        coordinates[next(iter(graph))] = (0, 0)
    else:
        # In a grid, corners are the only lights with two connections.
        corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]

        # Pick one corner as the origin.
        corner = corners[0]
        from_corner = distances(corner)

        # An adjacent corner is a different corner one grid side away.
        adjacent_corner = next(
            other
            for other in corners
            if other != corner and from_corner[other] == size - 1
        )

        from_adjacent = distances(adjacent_corner)

        for light in graph:
            # With corner at (0, 0) and adjacent_corner at (n - 1, 0):
            # distance_to_corner = x + y
            # distance_to_adjacent = (n - 1 - x) + y
            x = (from_corner[light] - from_adjacent[light] + size - 1) // 2
            y = from_corner[light] - x
            coordinates[light] = (x, y)

    middle = (size - 1) // 2
    middle_id = next(
        light for light, position in coordinates.items() if position == (middle, middle)
    )

    print("Day 6")
    print("#First Part")
    print(f"solution: {middle_id}")

    def orientations(x: int, y: int) -> list[tuple[int, int]]:
        # The eight rotations and reflections of a square grid.
        return [
            (x, y),
            (-x, y),
            (x, -y),
            (-x, -y),
            (y, x),
            (-y, x),
            (y, -x),
            (-y, -x),
        ]

    # The required positions of lights 1, 2, and 3 give the grid's orientation.
    target_positions = ((47, 30), (29, 59), (56, 35))
    anchor_1, anchor_2, anchor_3 = (coordinates[light] for light in (1, 2, 3))
    target_1, target_2, target_3 = target_positions

    our_side_1 = (anchor_2[0] - anchor_1[0], anchor_2[1] - anchor_1[1])
    our_side_2 = (anchor_3[0] - anchor_1[0], anchor_3[1] - anchor_1[1])
    target_side_1 = (target_2[0] - target_1[0], target_2[1] - target_1[1])
    target_side_2 = (target_3[0] - target_1[0], target_3[1] - target_1[1])

    light_2026 = None

    for index in range(8):
        if (
            orientations(*our_side_1)[index] == target_side_1
            and orientations(*our_side_2)[index] == target_side_2
        ):
            rotated_anchor = orientations(*anchor_1)[index]
            offset_x = target_1[0] - rotated_anchor[0]
            offset_y = target_1[1] - rotated_anchor[1]

            rotated_light = orientations(*coordinates[2026])[index]
            light_2026 = (
                rotated_light[0] + offset_x,
                rotated_light[1] + offset_y,
            )
            break

    assert light_2026 is not None

    print("#Second Part")
    print(f"solution: {light_2026[0]},{light_2026[1]}")


def get_day7_solution() -> None:
    input_data = puzzle.get_day7_input()

    locations: dict[str, tuple[int, int]] = {}
    relative: list[tuple[str, tuple[int, int], str]] = []
    between: list[tuple[str, str, str]] = []

    for line in input_data:
        if match := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", line):
            locations[match.group(1)] = (int(match.group(2)), int(match.group(3)))
        elif match := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", line):
            relative.append(
                (
                    match.group(1),
                    (int(match.group(2)), int(match.group(3))),
                    match.group(4),
                )
            )
        elif match := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            between.append((match.group(1), match.group(2), match.group(3)))
        else:
            raise ValueError(f"Unrecognised instruction: {line}")

    # Resolve every location whose coordinates can be derived from a known
    # location. Instructions for unrelated locations are simply left unresolved.
    changed = True
    while changed:
        changed = False

        for name, (dx, dy), reference in relative:
            if name in locations and reference not in locations:
                x, y = locations[name]
                locations[reference] = (x - dx, y - dy)
                changed = True
            elif reference in locations and name not in locations:
                x, y = locations[reference]
                locations[name] = (x + dx, y + dy)
                changed = True

        for name, first, second in between:
            if name in locations:
                x, y = locations[name]
                if first in locations and second not in locations:
                    first_x, first_y = locations[first]
                    locations[second] = (
                        2 * x - first_x,
                        2 * y - first_y,
                    )
                    changed = True
                elif second in locations and first not in locations:
                    second_x, second_y = locations[second]
                    locations[first] = (
                        2 * x - second_x,
                        2 * y - second_y,
                    )
                    changed = True
            elif first in locations and second in locations:
                first_x, first_y = locations[first]
                second_x, second_y = locations[second]
                locations[name] = (
                    (first_x + second_x) // 2,
                    (first_y + second_y) // 2,
                )
                changed = True

    shovel_x, shovel_y = locations["SHOVEL"]

    print("Day 7")
    print("#First Part")
    print(f"solution: {shovel_x},{shovel_y}")
