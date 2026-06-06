import heapq
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, weight):

        self.graph.setdefault(u, []).append((v, weight))
        self.graph.setdefault(v, []).append((u, weight))

    def bfs(self, start):

        visited = set()
        queue = deque([start])

        result = []

        while queue:

            node = queue.popleft()

            if node not in visited:

                visited.add(node)
                result.append(node)

                for neighbor, _ in self.graph[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        return result

    def dfs(self, start):

        visited = set()
        result = []

        def traverse(node):

            visited.add(node)
            result.append(node)

            for neighbor, _ in self.graph[node]:
                if neighbor not in visited:
                    traverse(neighbor)

        traverse(start)

        return result

    def dijkstra(self, start, end):

        distances = {
            node: float('inf')
            for node in self.graph
        }

        previous = {
            node: None
            for node in self.graph
        }

        distances[start] = 0

        pq = [(0, start)]

        while pq:

            current_distance, current_node = heapq.heappop(pq)

            if current_node == end:
                break

            for neighbor, weight in self.graph[current_node]:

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

    def visualize(self):

        G = nx.Graph()

        for node in self.graph:

            for neighbor, weight in self.graph[node]:

                G.add_edge(
                    node,
                    neighbor,
                    weight=weight
                )

        pos = nx.spring_layout(G)

        nx.draw(
            G,
            pos,
            with_labels=True,
            node_size=2000
        )

        labels = nx.get_edge_attributes(
            G,
            'weight'
        )

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=labels
        )

        plt.title(
            "Intelligent Route Planner"
        )

        plt.show()


def create_city():

    city = Graph()

    city.add_edge("A", "B", 4)
    city.add_edge("A", "C", 2)

    city.add_edge("B", "C", 1)
    city.add_edge("B", "D", 5)

    city.add_edge("C", "D", 8)
    city.add_edge("C", "E", 10)

    city.add_edge("D", "E", 2)
    city.add_edge("D", "F", 6)

    city.add_edge("E", "F", 3)

    return city


def main():

    city = create_city()

    print("\nCITY LOCATIONS:")
    print(city.graph.keys())

    print("\nBFS Traversal:")
    print(city.bfs("A"))

    print("\nDFS Traversal:")
    print(city.dfs("A"))

    source = input("\nEnter Source: ")
    destination = input("Enter Destination: ")

    path, distance = city.dijkstra(
        source,
        destination
    )

    print("\nSHORTEST ROUTE")
    print(" -> ".join(path))

    print(f"\nTotal Distance: {distance} km")

    print("\nROUTE SUMMARY")
    print(f"From {source} to {destination}")
    print(f"Route: {' -> '.join(path)}")
    print(f"Distance: {distance} km")

    choice = input(
        "\nVisualize Graph? (y/n): "
    )

    if choice.lower() == 'y':
        city.visualize()


if __name__ == "__main__":
    main()