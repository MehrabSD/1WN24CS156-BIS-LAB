import random
from concurrent.futures import ProcessPoolExecutor

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def objective(position):
    return position[0] ** 2 + position[1] ** 2


def update_cell(task):
    index, position, snapshot, rows, cols, iteration, total_iterations = task
    r, c = divmod(index, cols)
    neighbours = [index]
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            neighbours.append(nr * cols + nc)
    best_neighbour = min((snapshot[k] for k in neighbours), key=objective)

    rng = random.Random(1000 + iteration * len(snapshot) + index)
    noise = 0.12 * (1 - iteration / total_iterations)
    new_position = []
    for d in range(2):
        value = position[d] + 0.6 * (best_neighbour[d] - position[d]) + rng.uniform(-noise, noise)
        new_position.append(max(-5.0, min(5.0, value)))
    return new_position


def main():
    random.seed(42)
    rows = cols = 5
    iterations = 60
    cells = [[random.uniform(-5, 5), random.uniform(-5, 5)] for _ in range(rows * cols)]
    best_ever = min(cells, key=objective)[:]

    with ProcessPoolExecutor(max_workers=4) as executor:
        for iteration in range(iterations):
            snapshot = [cell[:] for cell in cells]
            tasks = [
                (i, snapshot[i], snapshot, rows, cols, iteration, iterations)
                for i in range(len(snapshot))
            ]
            cells = list(executor.map(update_cell, tasks))
            current_best = min(cells, key=objective)
            if objective(current_best) < objective(best_ever):
                best_ever = current_best[:]

    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Parallel Cellular Algorithm - Sphere Function Minimization")
    print(f"Grid size = {rows} x {cols}; worker processes = 4")
    print(f"Best cell position = ({best_ever[0]:.6f}, {best_ever[1]:.6f})")
    print(f"Minimum function value = {objective(best_ever):.8f}")


if __name__ == "__main__":
    main()
