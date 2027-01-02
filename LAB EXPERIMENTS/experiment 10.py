
import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

h = {
    'A': 3,
    'B': 2,
    'C': 1,
    'D': 0
}

def astar(start, goal):
    queue = [(h[start], 0, start, [start])]
    visited = set()

    while queue:
        f, cost, node, path = heapq.heappop(queue)

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                new_cost = cost + weight

                heapq.heappush(
                    queue,
                    (new_cost + h[neighbour],
                     new_cost,
                     neighbour,
                     path + [neighbour])
                )

print("Optimal Path:", astar('A', 'D'))
