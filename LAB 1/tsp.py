from itertools import permutations

def travelling_salesman(graph, start):
    n = len(graph)

    cities = [i for i in range(n) if i != start]

    min_cost = float('inf')
    best_path = []

    for path in permutations(cities):
        current_cost = 0
        current_city = start

        for city in path:
            current_cost += graph[current_city][city]
            current_city = city

        current_cost += graph[current_city][start]

        if current_cost < min_cost:
            min_cost = current_cost
            best_path = [start] + list(path) + [start]

    return min_cost, best_path


# -------- Main Program --------

n = int(input("Enter the number of cities: "))

print("Enter the distance matrix:")

graph = []
for i in range(n):
    row = list(map(int, input(f"Row {i+1}: ").split()))
    graph.append(row)

start = int(input("Enter the starting city (0 to {}): ".format(n-1)))

cost, path = travelling_salesman(graph, start)

print("\nMinimum Cost:", cost)
print("Optimal Path:", " -> ".join(map(str, path)))