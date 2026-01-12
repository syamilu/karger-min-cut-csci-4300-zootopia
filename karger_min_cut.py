"""
KARGER'S MINIMUM CUT ALGORITHM
CSCI 4300 - Computer and Complexity
Group Zootopia

This program implements Karger's randomized algorithm for finding
the minimum cut in an undirected graph.

Algorithm Overview:
- Repeatedly contract random edges until only 2 nodes remain
- The edges between these 2 nodes represent a cut
- Run many iterations and keep the smallest cut found
"""

import random
import copy
import time
import matplotlib.pyplot as plt
import networkx as nx


# ============================================================================
# PART 1: THE KARGER'S MINIMUM CUT ALGORITHM
# ============================================================================

def karger_single_iteration(vertices, edges, verbose=False):
    """
    Perform ONE iteration of Karger's algorithm.

    Parameters:
        vertices: list of node labels (e.g., [0, 1, 2, 3, 4, 5])
        edges: list of edges as tuples (e.g., [(0,1), (1,2), ...])
        verbose: if True, print each step (for demonstration)

    Returns:
        cut_value: number of edges crossing the cut
    """

    # Step 1: Create a working copy of the graph
    # We use a dictionary to track which original nodes are merged into each super-node
    # Example: {0: [0], 1: [1], 2: [2]} means each node is its own super-node initially
    super_nodes = {v: [v] for v in vertices}

    # Create a working copy of edges
    current_edges = list(edges)

    if verbose:
        print(f"\n  Starting with {len(super_nodes)} nodes and {len(current_edges)} edges")

    # Step 2: Keep contracting until only 2 super-nodes remain
    while len(super_nodes) > 2:

        # Step 2a: Pick a random edge
        edge_index = random.randint(0, len(current_edges) - 1)
        u, v = current_edges[edge_index]

        if verbose:
            print(f"\n  Picked edge ({u}, {v})")

        # Step 2b: Merge node v into node u (u becomes the super-node)
        # All vertices that were in v's group now belong to u's group
        super_nodes[u].extend(super_nodes[v])
        del super_nodes[v]  # Remove v from the graph

        if verbose:
            print(f"  Merged node {v} into node {u}")
            print(f"  Super-node {u} now contains: {super_nodes[u]}")

        # Step 2c: Update all edges - replace v with u
        new_edges = []
        self_loops_removed = 0

        for edge in current_edges:
            a, b = edge

            # Replace v with u in the edge
            if a == v:
                a = u
            if b == v:
                b = u

            # Step 2d: Remove self-loops (edges where both endpoints are the same)
            if a == b:
                self_loops_removed += 1
                continue  # Skip this edge (it's a self-loop)

            new_edges.append((a, b))

        current_edges = new_edges

        if verbose:
            print(f"  Removed {self_loops_removed} self-loops")
            print(f"  Remaining: {len(super_nodes)} super-nodes, {len(current_edges)} edges")

    # Step 3: Count the cut value
    # The remaining edges are the edges crossing the cut between the 2 super-nodes
    cut_value = len(current_edges)

    if verbose:
        remaining_nodes = list(super_nodes.keys())
        print(f"\n  FINAL: 2 super-nodes remain: {remaining_nodes}")
        print(f"  Super-node {remaining_nodes[0]} contains: {super_nodes[remaining_nodes[0]]}")
        print(f"  Super-node {remaining_nodes[1]} contains: {super_nodes[remaining_nodes[1]]}")
        print(f"  Cut value = {cut_value} edges between them")

    return cut_value


def karger_min_cut(vertices, edges, num_iterations, verbose_first=0):
    """
    Run Karger's algorithm multiple times and return the minimum cut found.

    Parameters:
        vertices: list of node labels
        edges: list of edges as tuples
        num_iterations: how many times to run the algorithm
        verbose_first: show detailed output for first N iterations

    Returns:
        min_cut: the smallest cut value found
        all_cuts: list of all cut values (for analysis)
    """

    all_cuts = []
    min_cut = float('inf')  # Start with infinity

    for i in range(num_iterations):
        # Show progress for large runs
        if num_iterations > 100 and (i + 1) % 100 == 0:
            print(f"  Completed {i + 1}/{num_iterations} iterations...")

        # Run one iteration
        verbose = (i < verbose_first)  # Only show details for first few iterations
        if verbose:
            print(f"\n{'='*50}")
            print(f"ITERATION {i + 1}")
            print(f"{'='*50}")

        cut = karger_single_iteration(vertices, edges, verbose=verbose)
        all_cuts.append(cut)

        # Track the minimum
        if cut < min_cut:
            min_cut = cut
            if verbose:
                print(f"\n  *** NEW MINIMUM CUT FOUND: {min_cut} ***")

    return min_cut, all_cuts


# ============================================================================
# PART 2: GRAPH CREATION FUNCTIONS
# ============================================================================

def create_small_graph():
    """
    Create the small example graph with 6 nodes and 8 edges.
    This is our test case with known minimum cut = 2.

    Graph structure:
        0 --- 1 --- 2
        |     |     |
        5 --- + --- 3
              |     |
              + --- 4
    """
    vertices = [0, 1, 2, 3, 4, 5]
    edges = [
        (0, 1),  # Edge between node 0 and node 1
        (0, 5),  # Edge between node 0 and node 5
        (1, 2),  # Edge between node 1 and node 2
        (1, 5),  # Edge between node 1 and node 5
        (2, 3),  # Edge between node 2 and node 3
        (2, 4),  # Edge between node 2 and node 4
        (3, 4),  # Edge between node 3 and node 4
        (4, 5),  # Edge between node 4 and node 5
    ]
    return vertices, edges


def create_twitter_graph(num_users=200, target_edges=1250):
    """
    Create a synthetic Twitter-like social network with 2 communities.

    Parameters:
        num_users: total number of users (nodes)
        target_edges: approximate number of connections (edges)

    The graph has:
        - Community A: users 0 to 99 (first half)
        - Community B: users 100 to 199 (second half)
        - Dense connections within each community
        - Sparse connections between communities
    """

    vertices = list(range(num_users))
    edges = []

    # Split users into two communities
    community_a = list(range(0, num_users // 2))           # Users 0-99
    community_b = list(range(num_users // 2, num_users))   # Users 100-199

    # Parameters for edge generation
    # Higher probability for same-community connections
    prob_within = 0.12   # Probability of edge within same community
    prob_between = 0.015  # Probability of edge between communities (much lower)

    # Generate edges within Community A
    for i in range(len(community_a)):
        for j in range(i + 1, len(community_a)):
            if random.random() < prob_within:
                edges.append((community_a[i], community_a[j]))

    # Generate edges within Community B
    for i in range(len(community_b)):
        for j in range(i + 1, len(community_b)):
            if random.random() < prob_within:
                edges.append((community_b[i], community_b[j]))

    # Generate edges between communities (the "bridge" edges)
    for user_a in community_a:
        for user_b in community_b:
            if random.random() < prob_between:
                edges.append((user_a, user_b))

    return vertices, edges, community_a, community_b


# ============================================================================
# PART 3: VISUALIZATION FUNCTIONS
# ============================================================================

def draw_graph(vertices, edges, filename, title, communities=None):
    """
    Draw the graph and save as PNG file.

    Parameters:
        vertices: list of nodes
        edges: list of edges
        filename: output filename (e.g., "small_graph.png")
        title: title for the plot
        communities: optional tuple (community_a, community_b) for coloring
    """

    # Create a NetworkX graph for visualization
    G = nx.Graph()
    G.add_nodes_from(vertices)
    G.add_edges_from(edges)

    # Set up the figure
    plt.figure(figsize=(12, 10))

    # Choose layout based on graph size
    if len(vertices) <= 20:
        # For small graphs, use spring layout with more spacing
        pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    else:
        # For large graphs, use community-aware layout
        if communities:
            # Position communities on opposite sides
            pos = {}
            community_a, community_b = communities

            # Community A on the left
            for i, node in enumerate(community_a):
                angle = (i / len(community_a)) * 2 * 3.14159
                pos[node] = (-1.5 + 0.8 * (i % 10) / 10,
                             -1 + 2 * (i // 10) / (len(community_a) // 10 + 1))

            # Community B on the right
            for i, node in enumerate(community_b):
                pos[node] = (0.7 + 0.8 * (i % 10) / 10,
                             -1 + 2 * (i // 10) / (len(community_b) // 10 + 1))

            # Apply spring layout to fine-tune positions
            pos = nx.spring_layout(G, pos=pos, k=0.5, iterations=50, seed=42)
        else:
            pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)

    # Set node colors
    if communities:
        community_a, community_b = communities
        node_colors = []
        for node in G.nodes():
            if node in community_a:
                node_colors.append('#3498db')  # Blue for Community A
            else:
                node_colors.append('#e74c3c')  # Red for Community B
    else:
        node_colors = '#3498db'  # Default blue

    # Draw the graph
    if len(vertices) <= 20:
        # Small graph: show node labels, larger nodes
        nx.draw(G, pos,
                node_color=node_colors,
                node_size=800,
                font_size=14,
                font_weight='bold',
                edge_color='#7f8c8d',
                width=2,
                with_labels=True)
    else:
        # Large graph: smaller nodes, no labels
        nx.draw(G, pos,
                node_color=node_colors,
                node_size=50,
                edge_color='#bdc3c7',
                width=0.5,
                alpha=0.8,
                with_labels=False)

        # Add legend for communities
        if communities:
            plt.scatter([], [], c='#3498db', s=100, label='Community A (Users 0-99)')
            plt.scatter([], [], c='#e74c3c', s=100, label='Community B (Users 100-199)')
            plt.legend(loc='upper right', fontsize=12)

    plt.title(title, fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()

    print(f"  Saved: {filename}")


def draw_results_histogram(all_cuts, filename, title, min_cut):
    """
    Draw a histogram of cut values found across all iterations.

    Parameters:
        all_cuts: list of cut values from all iterations
        filename: output filename
        title: title for the plot
        min_cut: the minimum cut value (to highlight)
    """

    plt.figure(figsize=(10, 6))

    # Create histogram
    unique_cuts = sorted(set(all_cuts))
    counts = [all_cuts.count(c) for c in unique_cuts]

    bars = plt.bar(unique_cuts, counts, color='#3498db', edgecolor='#2c3e50', linewidth=1.5)

    # Highlight the minimum cut bar
    min_cut_index = unique_cuts.index(min_cut)
    bars[min_cut_index].set_color('#27ae60')  # Green for minimum

    # Add labels
    plt.xlabel('Cut Value', fontsize=14)
    plt.ylabel('Frequency (Number of Times Found)', fontsize=14)
    plt.title(title, fontsize=16, fontweight='bold')

    # Add text annotation for minimum cut (positioned to the right side of chart)
    plt.annotate(f'Minimum Cut = {min_cut}\n({counts[min_cut_index]} times)',
                 xy=(min_cut, counts[min_cut_index]),
                 xytext=(max(unique_cuts) + 0.5, max(counts) * 0.8),
                 fontsize=12,
                 arrowprops=dict(arrowstyle='->', color='#27ae60'),
                 color='#27ae60',
                 fontweight='bold')

    # Set x-axis to show only integer values
    plt.xticks(unique_cuts)

    plt.tight_layout()
    plt.savefig(filename, dpi=150, bbox_inches='tight')
    plt.close()

    print(f"  Saved: {filename}")


# ============================================================================
# PART 4: MAIN PROGRAM
# ============================================================================

if __name__ == "__main__":

    print("=" * 60)
    print("KARGER'S MINIMUM CUT ALGORITHM")
    print("CSCI 4300 - Computer and Complexity")
    print("Group Zootopia")
    print("=" * 60)

    # Set random seed for reproducibility (optional - remove for true randomness)
    random.seed(42)

    # ========================================================================
    # TEST 1: Small Graph (6 nodes, 8 edges)
    # ========================================================================

    print("\n" + "=" * 60)
    print("TEST 1: Small Graph")
    print("=" * 60)

    # Create the small graph
    small_vertices, small_edges = create_small_graph()

    print(f"\nGraph Information:")
    print(f"  Vertices: {len(small_vertices)} nodes: {small_vertices}")
    print(f"  Edges: {len(small_edges)} edges: {small_edges}")
    print(f"  Expected minimum cut: 2")

    # Run Karger's algorithm with verbose output for first 2 iterations
    print("\n" + "-" * 40)
    print("Running Algorithm (showing first 2 iterations in detail)")
    print("-" * 40)

    num_iterations_small = 100

    start_time = time.time()
    min_cut_small, all_cuts_small = karger_min_cut(
        small_vertices,
        small_edges,
        num_iterations=num_iterations_small,
        verbose_first=2  # Show details for first 2 iterations
    )
    end_time = time.time()
    time_small = end_time - start_time

    # Calculate statistics
    times_found_min = all_cuts_small.count(min_cut_small)
    avg_cut_small = sum(all_cuts_small) / len(all_cuts_small)

    print("\n" + "-" * 40)
    print("RESULTS - Small Graph")
    print("-" * 40)
    print(f"  Minimum cut found: {min_cut_small}")
    print(f"  Times found: {times_found_min}/{num_iterations_small} iterations")
    print(f"  Average cut value: {avg_cut_small:.2f}")
    print(f"  Time taken: {time_small:.4f} seconds")

    # Draw visualizations for small graph
    print("\nGenerating visualizations...")
    draw_graph(small_vertices, small_edges,
               "small_graph.png",
               f"Small Graph (6 nodes, 8 edges)\nExpected Min Cut = 2")

    draw_results_histogram(all_cuts_small,
                          "small_results.png",
                          f"Karger's Algorithm Results - Small Graph\n({num_iterations_small} iterations)",
                          min_cut_small)

    # ========================================================================
    # TEST 2: Twitter-like Social Network (200 nodes)
    # ========================================================================

    print("\n" + "=" * 60)
    print("TEST 2: Twitter-like Social Network")
    print("=" * 60)

    # Create the Twitter graph
    print("\nGenerating synthetic Twitter network...")
    twitter_vertices, twitter_edges, comm_a, comm_b = create_twitter_graph(
        num_users=200,
        target_edges=1250
    )

    print(f"\nGraph Information:")
    print(f"  Vertices: {len(twitter_vertices)} users")
    print(f"  Edges: {len(twitter_edges)} connections")
    print(f"  Community A: Users 0-99 ({len(comm_a)} users)")
    print(f"  Community B: Users 100-199 ({len(comm_b)} users)")

    # Count edges between communities (this gives us an idea of expected min cut)
    between_edges = sum(1 for u, v in twitter_edges
                        if (u in comm_a and v in comm_b) or (u in comm_b and v in comm_a))
    print(f"  Edges between communities: {between_edges}")

    # Run Karger's algorithm (no verbose output for large graph)
    print("\n" + "-" * 40)
    print("Running Algorithm")
    print("-" * 40)

    num_iterations_twitter = 500
    print(f"  Running {num_iterations_twitter} iterations...")

    start_time = time.time()
    min_cut_twitter, all_cuts_twitter = karger_min_cut(
        twitter_vertices,
        twitter_edges,
        num_iterations=num_iterations_twitter,
        verbose_first=0  # No verbose output for large graph
    )
    end_time = time.time()
    time_twitter = end_time - start_time

    # Calculate statistics
    times_found_twitter = all_cuts_twitter.count(min_cut_twitter)
    avg_cut_twitter = sum(all_cuts_twitter) / len(all_cuts_twitter)

    print("\n" + "-" * 40)
    print("RESULTS - Twitter Network")
    print("-" * 40)
    print(f"  Minimum cut found: {min_cut_twitter}")
    print(f"  Times found: {times_found_twitter}/{num_iterations_twitter} iterations")
    print(f"  Average cut value: {avg_cut_twitter:.2f}")
    print(f"  Time taken: {time_twitter:.2f} seconds")

    # Draw visualizations for Twitter graph
    print("\nGenerating visualizations...")
    draw_graph(twitter_vertices, twitter_edges,
               "twitter_graph.png",
               f"Twitter-like Social Network\n({len(twitter_vertices)} users, {len(twitter_edges)} connections, 2 communities)",
               communities=(comm_a, comm_b))

    draw_results_histogram(all_cuts_twitter,
                          "twitter_results.png",
                          f"Karger's Algorithm Results - Twitter Network\n({num_iterations_twitter} iterations)",
                          min_cut_twitter)

    # ========================================================================
    # SUMMARY TABLE
    # ========================================================================

    print("\n" + "=" * 60)
    print("SUMMARY TABLE")
    print("=" * 60)
    print(f"\n{'Graph':<20} {'Nodes':<8} {'Edges':<8} {'Min Cut':<10} {'Iterations':<12} {'Time (s)':<10}")
    print("-" * 68)
    print(f"{'Small Graph':<20} {len(small_vertices):<8} {len(small_edges):<8} {min_cut_small:<10} {num_iterations_small:<12} {time_small:<10.4f}")
    print(f"{'Twitter Network':<20} {len(twitter_vertices):<8} {len(twitter_edges):<8} {min_cut_twitter:<10} {num_iterations_twitter:<12} {time_twitter:<10.2f}")

    print("\n" + "=" * 60)
    print("OUTPUT FILES GENERATED")
    print("=" * 60)
    print("  1. small_graph.png    - Visualization of small example graph")
    print("  2. small_results.png  - Histogram of cut values (small graph)")
    print("  3. twitter_graph.png  - Visualization of Twitter network")
    print("  4. twitter_results.png - Histogram of cut values (Twitter)")

    print("\n" + "=" * 60)
    print("ALGORITHM COMPLETE")
    print("=" * 60)
