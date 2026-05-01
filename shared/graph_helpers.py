import networkx as nx
import matplotlib.pyplot as plt


def draw_semantic_net(G, title=""):
    pos = nx.spring_layout(G, seed=42, k=2.5)
    fig, ax = plt.subplots(figsize=(10, 6))

    nx.draw_networkx_nodes(G, pos, node_color="#E3F2FD", node_size=2000,
                           edgecolors="#185FA5", ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold", ax=ax)

    edge_labels = nx.get_edge_attributes(G, "relation")
    nx.draw_networkx_edges(G, pos, arrows=True, arrowstyle="-|>",
                           arrowsize=15, edge_color="#666", ax=ax)

    if edge_labels:
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels,
                                     font_size=8, ax=ax)

    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.axis("off")
    plt.tight_layout()
    plt.show()
