import math
import random

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def decode(chromosome):
    return int(chromosome, 2) / (2 ** len(chromosome) - 1)


def fitness(chromosome):
    x = decode(chromosome)
    return x * math.sin(10 * math.pi * x) + 1


def select_parent(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)


def crossover(parent1, parent2, rate):
    if random.random() < rate:
        point = random.randint(1, len(parent1) - 1)
        return parent1[:point] + parent2[point:], parent2[:point] + parent1[point:]
    return parent1, parent2


def mutate(chromosome, rate):
    bits = list(chromosome)
    for i in range(len(bits)):
        if random.random() < rate:
            bits[i] = "1" if bits[i] == "0" else "0"
    return "".join(bits)


def main():
    random.seed(42)
    population_size = 30
    generations = 80
    crossover_rate = 0.8
    mutation_rate = 0.015
    bits = 10

    population = [format(random.randrange(2 ** bits), f"0{bits}b") for _ in range(population_size)]

    for _ in range(generations):
        elite = max(population, key=fitness)
        new_population = [elite]
        while len(new_population) < population_size:
            p1 = select_parent(population)
            p2 = select_parent(population)
            c1, c2 = crossover(p1, p2, crossover_rate)
            new_population.append(mutate(c1, mutation_rate))
            if len(new_population) < population_size:
                new_population.append(mutate(c2, mutation_rate))
        population = new_population

    best = max(population, key=fitness)
    best_x = decode(best)
    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Genetic Algorithm - Function Maximization")
    print(f"Best x = {best_x:.4f}")
    print(f"Maximum fitness = {fitness(best):.4f}")


if __name__ == "__main__":
    main()
