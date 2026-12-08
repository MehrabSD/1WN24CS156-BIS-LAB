import math
import random

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def objective(position):
    return position[0] ** 2 + position[1] ** 2


def levy_step(beta=1.5):
    numerator = math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
    denominator = math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2))
    sigma = (numerator / denominator) ** (1 / beta)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / (abs(v) ** (1 / beta) + 1e-12)


def limit(value):
    return max(-5.0, min(5.0, value))


def main():
    random.seed(42)
    nest_count = 20
    discovery_probability = 0.25
    iterations = 500
    nests = [[random.uniform(-5, 5), random.uniform(-5, 5)] for _ in range(nest_count)]
    best = min(nests, key=objective)[:]

    for _ in range(iterations):
        for i in range(nest_count):
            step = levy_step()
            candidate = [
                limit(nests[i][d] + 0.05 * step * (nests[i][d] - best[d]))
                for d in range(2)
            ]
            j = random.randrange(nest_count)
            if objective(candidate) < objective(nests[j]):
                nests[j] = candidate

        for i in range(nest_count):
            if random.random() < discovery_probability:
                nests[i] = [random.uniform(-5, 5), random.uniform(-5, 5)]

        current_best = min(nests, key=objective)
        if objective(current_best) < objective(best):
            best = current_best[:]

    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Cuckoo Search - Sphere Function Minimization")
    print(f"Best nest = ({best[0]:.6f}, {best[1]:.6f})")
    print(f"Minimum function value = {objective(best):.8f}")


if __name__ == "__main__":
    main()
