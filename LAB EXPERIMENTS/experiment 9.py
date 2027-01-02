
import heapq

graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': []
}

heuristic = {
    'A': 5,
    'B': 4,
    'C': 2,
    'D': 3,
    'E': 0
}

def greedy(start, goal):
    queue = [(heuristic[start], start)]
    visited = set()

    while queue:
        h, node = heapq.heappop(queue)

        if node == goal:
            print("Goal reached:", node)
            return

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbour in graph[node]:
                heapq.heappush(
                    queue,
                    (heuristic[neighbour], neighbour)
                )

greedy('A', 'E')
