import random

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def objective(position):
    return position[0] ** 2 + position[1] ** 2


def limit(value):
    return max(-5.0, min(5.0, value))


def main():
    random.seed(42)
    wolf_count = 20
    iterations = 100
    wolves = [[random.uniform(-5, 5), random.uniform(-5, 5)] for _ in range(wolf_count)]

    for step in range(iterations):
        ranked = sorted(wolves, key=objective)
        alpha, beta, delta = ranked[0][:], ranked[1][:], ranked[2][:]
        a = 2 - 2 * step / iterations
        updated = []

        for wolf in wolves:
            new_position = []
            for d in range(2):
                estimates = []
                for leader in (alpha, beta, delta):
                    r1, r2 = random.random(), random.random()
                    A = 2 * a * r1 - a
                    C = 2 * r2
                    D = abs(C * leader[d] - wolf[d])
                    estimates.append(leader[d] - A * D)
                new_position.append(limit(sum(estimates) / 3))
            updated.append(new_position)
        wolves = updated

    best = min(wolves, key=objective)
    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Grey Wolf Optimizer - Sphere Function Minimization")
    print(f"Best position = ({best[0]:.6f}, {best[1]:.6f})")
    print(f"Minimum function value = {objective(best):.8f}")


if __name__ == "__main__":
    main()
