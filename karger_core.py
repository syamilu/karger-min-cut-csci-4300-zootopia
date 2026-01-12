"""
KARGER'S MINIMUM CUT ALGORITHM - CORE IMPLEMENTATION
CSCI 4300 - Computer and Complexity | Group Zootopia

This file contains only the essential algorithm code for report documentation.
"""

import random


def karger_single_iteration(vertices, edges):
    """
    Perform ONE iteration of Karger's algorithm.

    Parameters:
        vertices: list of node labels (e.g., [0, 1, 2, 3, 4, 5])
        edges: list of edges as tuples (e.g., [(0,1), (1,2), ...])

    Returns:
        cut_value: number of edges crossing the cut
    """

    # Step 1: Create super-nodes (each vertex starts as its own super-node)
    super_nodes = {v: [v] for v in vertices}
    current_edges = list(edges)

    # Step 2: Contract until only 2 super-nodes remain
    while len(super_nodes) > 2:

        # Step 2a: Pick a random edge
        edge_index = random.randint(0, len(current_edges) - 1)
        u, v = current_edges[edge_index]

        # Step 2b: Merge vertex v into vertex u
        super_nodes[u].extend(super_nodes[v])
        del super_nodes[v]

        # Step 2c: Update edges - replace v with u, remove self-loops
        new_edges = []
        for a, b in current_edges:
            if a == v: a = u
            if b == v: b = u
            if a != b:  # Skip self-loops
                new_edges.append((a, b))
        current_edges = new_edges

    # Step 3: Count remaining edges = cut value
    return len(current_edges)


def karger_min_cut(vertices, edges, num_iterations):
    """
    Run Karger's algorithm multiple times to find minimum cut.

    Parameters:
        vertices: list of node labels
        edges: list of edges as tuples
        num_iterations: number of times to run the algorithm

    Returns:
        min_cut: the smallest cut value found
    """

    min_cut = float('inf')

    for i in range(num_iterations):
        cut = karger_single_iteration(vertices, edges)
        if cut < min_cut:
            min_cut = cut

    return min_cut


# ============================================================
# EXAMPLE USAGE
# ============================================================

if __name__ == "__main__":

    # Define a simple graph
    vertices = [0, 1, 2, 3, 4, 5]
    edges = [
        (0, 1), (0, 5), (1, 2), (1, 5),
        (2, 3), (2, 4), (3, 4), (4, 5)
    ]

    # Run algorithm
    result = karger_min_cut(vertices, edges, num_iterations=100)
    print(f"Minimum cut found: {result}")
