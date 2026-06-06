import heapq
from collections import deque

def bfs(graph, start):

    visited = set()
    queue = deque([start])

    result = []

    while queue:

        node = queue.popleft()

        if node not in visited:

            visited.add(node)
            result.append(node)

            for neighbor, _ in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return result


def dfs(graph, start):

    visited = set()
    result = []

    def traverse(node):

        visited.add(node)
        result.append(node)

        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                traverse(neighbor)

    traverse(start)

    return result


def dijkstra(graph, start, end):

    distances = {
        node: float('inf')
        for node in graph
    }

    previous = {
        node: None
        for node in graph
    }

    distances[start] = 0

    pq = [(0, start)]

    while pq:

        current_distance, current_node = heapq.heappop(pq)

        for neighbor, weight in graph[current_node]:

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    pq,
                    (distance, neighbor)
                )

    path = []

    current = end

    while current:

        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[end]