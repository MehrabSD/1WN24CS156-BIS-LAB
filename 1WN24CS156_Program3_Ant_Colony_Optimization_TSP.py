import math
import random

STUDENT_NAME = "Mehrab Singh Dhillon"
USN = "1WN24CS156"


def distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def route_length(route, cities):
    return sum(distance(cities[route[i]], cities[route[(i + 1) % len(route)]]) for i in range(len(route)))


def choose_next(current, unvisited, pheromone, distances, alpha, beta):
    weights = [(pheromone[current][city] ** alpha) * (1 / distances[current][city]) ** beta for city in unvisited]
    pick = random.random() * sum(weights)
    running = 0.0
    for city, weight in zip(unvisited, weights):
        running += weight
        if running >= pick:
            return city
    return unvisited[-1]


def main():
    random.seed(42)
    cities = [(0, 0), (1, 5), (5, 2), (6, 6), (8, 3)]
    n, ants, iterations = len(cities), 12, 70
    alpha, beta, evaporation, deposit_amount = 1.0, 3.0, 0.5, 100.0
    distances = [[0.0 if i == j else distance(cities[i], cities[j]) for j in range(n)] for i in range(n)]
    pheromone = [[1.0 for _ in range(n)] for _ in range(n)]
    best_route, best_length = None, float("inf")

    for _ in range(iterations):
        tours = []
        for _ in range(ants):
            route, unvisited = [0], set(range(1, n))
            while unvisited:
                nxt = choose_next(route[-1], sorted(unvisited), pheromone, distances, alpha, beta)
                route.append(nxt)
                unvisited.remove(nxt)
            length = route_length(route, cities)
            tours.append((route, length))
            if length < best_length:
                best_route, best_length = route[:], length

        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - evaporation)
        for route, length in tours:
            deposit = deposit_amount / length
            for i in range(n):
                a, b = route[i], route[(i + 1) % n]
                pheromone[a][b] += deposit
                pheromone[b][a] += deposit

    closed_route = best_route + [best_route[0]]
    print(f"Student Name: {STUDENT_NAME}")
    print(f"USN: {USN}")
    print("Ant Colony Optimization - Traveling Salesman Problem")
    print("Best route = " + " -> ".join(map(str, closed_route)))
    print(f"Shortest distance = {best_length:.4f}")


if __name__ == "__main__":
    main()
