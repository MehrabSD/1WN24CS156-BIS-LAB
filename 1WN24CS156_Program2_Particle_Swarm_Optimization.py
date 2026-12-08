import random

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def objective(position):
    x, y = position
    return x * x + y * y


def main():
    random.seed(42)
    particle_count = 30
    iterations = 100
    w, c1, c2 = 0.7, 1.5, 1.5

    positions = [[random.uniform(-5, 5), random.uniform(-5, 5)] for _ in range(particle_count)]
    velocities = [[random.uniform(-1, 1), random.uniform(-1, 1)] for _ in range(particle_count)]
    personal_best = [p[:] for p in positions]
    global_best = min(personal_best, key=objective)[:]

    for _ in range(iterations):
        for i in range(particle_count):
            for d in range(2):
                r1, r2 = random.random(), random.random()
                velocities[i][d] = (
                    w * velocities[i][d]
                    + c1 * r1 * (personal_best[i][d] - positions[i][d])
                    + c2 * r2 * (global_best[d] - positions[i][d])
                )
                positions[i][d] += velocities[i][d]
                positions[i][d] = max(-5, min(5, positions[i][d]))

            if objective(positions[i]) < objective(personal_best[i]):
                personal_best[i] = positions[i][:]
            if objective(personal_best[i]) < objective(global_best):
                global_best = personal_best[i][:]

    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Particle Swarm Optimization - Sphere Function Minimization")
    print(f"Best position = ({global_best[0]:.6f}, {global_best[1]:.6f})")
    print(f"Minimum function value = {objective(global_best):.8f}")


if __name__ == "__main__":
    main()
