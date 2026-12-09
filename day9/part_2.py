from collections import deque
from pathlib import Path

CONNECTIONS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL"}
PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
UNKNOWN, EXCLUDED, INCLUDED = -1, 0, 1

def build_board(board):
    tiles = {
        (row, col): tile
        for row, line in enumerate(board)
        for col, tile in enumerate(line)
        if tile != "#"
    }
    adjacent = {position: {} for position in tiles}
    edges = []
    for row, col in tiles:
        position = (row, col)
        for neighbor, direction, opposite in [((row + 1, col), "D", "U"), ((row, col + 1), "R", "L")]:
            if neighbor in tiles:
                adjacent[position][direction] = len(edges)
                adjacent[neighbor][opposite] = len(edges)
                edges.append((position, neighbor))

    states = [UNKNOWN] * len(edges)
    for position, tile in tiles.items():
        if tile == ".":
            continue
        for direction, edge in adjacent[position].items():
            state = INCLUDED if direction in CONNECTIONS[tile] else EXCLUDED
            if states[edge] not in (UNKNOWN, state):
                raise ValueError("Two fixed traces disagree on their connection.")
            states[edge] = state
    return adjacent, edges, states


def propagate(adjacent, edges, states):
    parent = {position: position for position in adjacent}
    size = dict.fromkeys(adjacent, 1)

    def root(position):
        while parent[position] != position:
            parent[position] = parent[parent[position]]
            position = parent[position]
        return position

    def join(edge):
        first, second = edges[edge]
        first, second = root(first), root(second)
        if first == second:
            return size[first] == len(adjacent)
        if size[first] < size[second]:
            first, second = second, first
        parent[second] = first
        size[first] += size[second]
        return True

    for edge, state in enumerate(states):
        if state == INCLUDED and not join(edge):
            return False

    pending = deque(adjacent)
    while True:
        while pending:
            position = pending.popleft()
            incident = adjacent[position].values()
            included = sum(states[edge] == INCLUDED for edge in incident)
            unknown = [edge for edge in incident if states[edge] == UNKNOWN]
            needed = 2 - included
            if not 0 <= needed <= len(unknown):
                return False
            if needed == 0 or needed == len(unknown):
                for edge in unknown:
                    states[edge] = INCLUDED if needed else EXCLUDED
                    if needed and not join(edge):
                        return False
                    pending.extend(edges[edge])

        for edge, state in enumerate(states):
            if state == UNKNOWN:
                first, second = edges[edge]
                component = root(first)
                if component == root(second) and size[component] < len(adjacent):
                    states[edge] = EXCLUDED
                    pending.extend(edges[edge])

        if not pending:
            return True


def repair_board(board):
    adjacent, edges, states = build_board(board)
    if not propagate(adjacent, edges, states):
        raise ValueError("The traces cannot form a single loop.")
    if UNKNOWN in states:
        raise ValueError(f"Still undecided: {states.count(UNKNOWN)} connections.")

    shape_for = {frozenset(directions): shape for shape, directions in CONNECTIONS.items()}
    return {
        position: shape_for[frozenset(direction for direction, edge in incident.items() if states[edge] == INCLUDED)]
        for position, incident in adjacent.items()
    }


def print_time(traces):
    return sum(PRINT_TIMES[shape] * (1 + row + 1000 * col) for (row, col), shape in traces.items())

if __name__ == "__main__":
    input_path = Path(__file__).with_name("input.txt")
    board = input_path.read_text(encoding="utf-8").splitlines()
    print(print_time(repair_board(board)))
