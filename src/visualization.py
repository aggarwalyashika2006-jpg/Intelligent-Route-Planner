import networkx as nx
import matplotlib.pyplot as plt

def draw_graph(graph):

    G = nx.Graph()

    for node in graph:

        for neighbor, weight in graph[node]:
            G.add_edge(
                node,
                neighbor,
                weight=weight
            )

    fig, ax = plt.subplots(figsize=(8, 6))

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2500,
        ax=ax
    )

    labels = nx.get_edge_attributes(
        G,
        'weight'
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=labels,
        ax=ax
    )

    return fig