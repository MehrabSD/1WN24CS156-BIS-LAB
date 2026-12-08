import random

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def express(chromosome):
    x_code = (chromosome[0] + chromosome[1]) / (2 * 255)
    y_code = (chromosome[2] + chromosome[3]) / (2 * 255)
    return [10 * x_code - 5, 10 * y_code - 5]


def fitness(chromosome):
    x, y = express(chromosome)
    return x * x + y * y


def select_parent(population):
    return min(random.sample(population, 3), key=fitness)[:]


def crossover(parent1, parent2, rate):
    if random.random() < rate:
        point = random.randint(1, len(parent1) - 1)
        return parent1[:point] + parent2[point:], parent2[:point] + parent1[point:]
    return parent1[:], parent2[:]


def mutate(chromosome, rate):
    child = chromosome[:]
    for i in range(len(child)):
        if random.random() < rate:
            child[i] = random.randint(0, 255)
    return child


def main():
    random.seed(42)
    population_size = 40
    generations = 120
    crossover_rate = 0.85
    mutation_rate = 0.04
    population = [[random.randint(0, 255) for _ in range(4)] for _ in range(population_size)]

    for _ in range(generations):
        elite = min(population, key=fitness)[:]
        new_population = [elite]
        while len(new_population) < population_size:
            p1 = select_parent(population)
            p2 = select_parent(population)
            c1, c2 = crossover(p1, p2, crossover_rate)
            new_population.append(mutate(c1, mutation_rate))
            if len(new_population) < population_size:
                new_population.append(mutate(c2, mutation_rate))
        population = new_population

    best = min(population, key=fitness)
    x, y = express(best)
    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Gene Expression Algorithm - Sphere Function Minimization")
    print(f"Best expressed solution = ({x:.6f}, {y:.6f})")
    print(f"Minimum function value = {fitness(best):.8f}")


if __name__ == "__main__":
    main()
