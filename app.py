import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import heapq
import time
from collections import deque

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Intelligent Route Planner",
    page_icon="🗺️",
    layout="wide"
)

# ==================================================
# GRAPH CLASS
# ==================================================

class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, weight):

        self.graph.setdefault(u, []).append((v, weight))
        self.graph.setdefault(v, []).append((u, weight))

    # BFS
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

    # DFS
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

    # Dijkstra
    def dijkstra(self, start, end):

        distances = {
            node: float("inf")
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

            if current_distance > distances[current_node]:
                continue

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

    # A* Search
    def a_star(self, start, end):

        heuristic = {
            "Connaught Place": 8,
            "India Gate": 7,
            "Karol Bagh": 6,
            "AIIMS": 4,
            "Rajiv Chowk": 3,
            "New Delhi Railway Station": 2,
            "Airport": 0
        }

        open_set = []

        heapq.heappush(
            open_set,
            (0, start)
        )

        came_from = {}

        g_score = {
            node: float("inf")
            for node in self.graph
        }

        g_score[start] = 0

        f_score = {
            node: float("inf")
            for node in self.graph
        }

        f_score[start] = heuristic[start]

        while open_set:

            _, current = heapq.heappop(open_set)

            if current == end:

                path = [current]

                while current in came_from:

                    current = came_from[current]
                    path.append(current)

                path.reverse()

                return path, g_score[end]

            for neighbor, weight in self.graph[current]:

                temp_g = g_score[current] + weight

                if temp_g < g_score[neighbor]:

                    came_from[neighbor] = current

                    g_score[neighbor] = temp_g

                    f_score[neighbor] = (
                        temp_g +
                        heuristic[neighbor]
                    )

                    heapq.heappush(
                        open_set,
                        (
                            f_score[neighbor],
                            neighbor
                        )
                    )

        return [], float("inf")


# ==================================================
# CREATE CITY
# ==================================================

city = Graph()

city.add_edge("Connaught Place", "India Gate", 3)
city.add_edge("Connaught Place", "Karol Bagh", 5)

city.add_edge("India Gate", "AIIMS", 4)
city.add_edge("India Gate", "Rajiv Chowk", 2)

city.add_edge("Karol Bagh", "Rajiv Chowk", 3)

city.add_edge("Rajiv Chowk", "New Delhi Railway Station", 4)

city.add_edge("AIIMS", "Airport", 8)

city.add_edge(
    "New Delhi Railway Station",
    "Airport",
    5
)

# ==================================================
# TITLE
# ==================================================

st.title("🗺️ Intelligent Route Planner")

st.markdown(
"""
Find the shortest route using

- BFS
- DFS
- Dijkstra
- A* Search

Industry Inspired DSA Project
"""
)

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.header("Settings")

locations = list(city.graph.keys())

source = st.sidebar.selectbox(
    "Source",
    locations
)

destination = st.sidebar.selectbox(
    "Destination",
    locations
)

algorithm = st.sidebar.selectbox(
    "Algorithm",
    [
        "Dijkstra",
        "A*"
    ]
)

traffic = st.sidebar.selectbox(
    "Traffic Level",
    [
        "Normal",
        "Medium",
        "Heavy"
    ]
)

# ==================================================
# TRAFFIC MULTIPLIER
# ==================================================

traffic_factor = 1

if traffic == "Medium":
    traffic_factor = 1.3

elif traffic == "Heavy":
    traffic_factor = 1.7

# ==================================================
# ANALYTICS
# ==================================================

total_nodes = len(city.graph)

total_edges = sum(
    len(v)
    for v in city.graph.values()
) // 2

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Total Locations",
        total_nodes
    )

with col2:

    st.metric(
        "Total Roads",
        total_edges
    )

# ==================================================
# BFS DFS
# ==================================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("BFS Traversal")

    st.write(
        " ➜ ".join(
            city.bfs(source)
        )
    )

with col2:

    st.subheader("DFS Traversal")

    st.write(
        " ➜ ".join(
            city.dfs(source)
        )
    )

# ==================================================
# ROUTE SEARCH
# ==================================================

if st.button("Find Best Route"):

    start_time = time.time()

    if algorithm == "Dijkstra":

        path, distance = city.dijkstra(
            source,
            destination
        )

    else:

        path, distance = city.a_star(
            source,
            destination
        )

    distance *= traffic_factor

    end_time = time.time()

    execution_time = (
        end_time -
        start_time
    )

    st.success(
        "Route Found Successfully"
    )

    st.subheader(
        "Recommended Route"
    )

    st.write(
        " ➜ ".join(path)
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Distance",
            f"{distance:.2f} km"
        )

    with c2:

        st.metric(
            "Algorithm",
            algorithm
        )

    with c3:

        st.metric(
            "Execution Time",
            f"{execution_time:.6f}s"
        )

    # Route History

    if "history" not in st.session_state:
        st.session_state.history = []

    st.session_state.history.append(
        f"{source} ➜ {destination}"
    )

    st.subheader(
        "Route History"
    )

    for item in st.session_state.history:
        st.write(item)

    report = f"""
INTELLIGENT ROUTE PLANNER REPORT

Source:
{source}

Destination:
{destination}

Algorithm:
{algorithm}

Traffic:
{traffic}

Route:
{' -> '.join(path)}

Distance:
{distance:.2f} km

Execution Time:
{execution_time:.6f}s
"""

    st.download_button(
        "Download Report",
        report,
        file_name="route_report.txt"
    )

# ==================================================
# GRAPH VISUALIZATION
# ==================================================

st.subheader("City Network")

G = nx.Graph()

for node in city.graph:

    for neighbor, weight in city.graph[node]:

        G.add_edge(
            node,
            neighbor,
            weight=weight
        )

fig, ax = plt.subplots(
    figsize=(10, 6)
)

pos = nx.spring_layout(
    G,
    seed=42
)

nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=3000,
    font_size=8,
    ax=ax
)

labels = nx.get_edge_attributes(
    G,
    "weight"
)

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=labels,
    ax=ax
)

st.pyplot(fig)

# ==================================================
# COMPLEXITY PANEL
# ==================================================

st.subheader(
    "Algorithm Complexity"
)

st.table(
    {
        "Algorithm": [
            "BFS",
            "DFS",
            "Dijkstra",
            "A*"
        ],

        "Complexity": [
            "O(V + E)",
            "O(V + E)",
            "O((V+E) log V)",
            "O(E)"
        ]
    }
)