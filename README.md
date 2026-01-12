# Karger's Minimum Cut Algorithm
## CSCI 4300 - Computer and Complexity | Group Zootopia

---

## What is the Minimum Cut Problem?

Given a graph with nodes and edges, the **minimum cut** is the smallest number of edges you need to remove to split the graph into two separate parts.

**Real-world example:** In a social network, the minimum cut represents the fewest friendships you'd need to break to divide users into two disconnected groups.

---

## How Karger's Algorithm Works

Karger's algorithm finds the minimum cut using a simple randomized approach:

1. **Pick** a random edge
2. **Merge** the two connected nodes into one "super-node"
3. **Remove** any self-loops (edges connecting a node to itself)
4. **Repeat** until only 2 super-nodes remain
5. **Count** the edges between them = cut value

Since it's randomized, we run it many times and keep the smallest cut found.

---

## Output Visualizations

### 1. Small Graph (`small_graph.png`)

![Small Graph](small_graph.png)

**What it shows:** A simple test graph with 6 nodes and 8 edges.

| Property | Value |
|----------|-------|
| Nodes | 6 (labeled 0-5) |
| Edges | 8 connections |
| Expected Min Cut | 2 |

**Purpose:** This small graph lets us verify the algorithm works correctly. The expected minimum cut is 2, which our algorithm successfully finds.

---

### 2. Small Graph Results (`small_results.png`)

![Small Results](small_results.png)

**What it shows:** Distribution of cut values found across 100 iterations.

| Cut Value | Meaning |
|-----------|---------|
| **2** (green bar) | Minimum cut - the correct answer |
| 3, 4 (blue bars) | Larger cuts found in some iterations |

**Key insight:** The algorithm found the minimum cut (2) in about 53% of iterations. This demonstrates that while Karger's algorithm doesn't always find the minimum on the first try, running multiple iterations gives high confidence in finding the correct answer.

---

### 3. Twitter Network (`twitter_graph.png`)

![Twitter Graph](twitter_graph.png)

**What it shows:** A synthetic social network simulating Twitter users.

| Property | Value |
|----------|-------|
| Users (nodes) | 200 |
| Connections (edges) | ~1,340 |
| Communities | 2 |

**Color coding:**
- **Blue nodes** = Community A (Users 0-99)
- **Red nodes** = Community B (Users 100-199)

**Graph structure:**
- Dense connections *within* each community (users interact more with their own group)
- Sparse connections *between* communities (fewer cross-group friendships)

This mimics real social networks where people form tight-knit communities with fewer connections to outsiders.

---

### 4. Twitter Network Results (`twitter_results.png`)

![Twitter Results](twitter_results.png)

**What it shows:** Distribution of cut values found across 500 iterations.

| Observation | Value |
|-------------|-------|
| Minimum cut found | 5 |
| Times found | 80/500 (16%) |
| Average cut | ~9 |

**Key insights:**

1. **The minimum cut (5)** represents the smallest number of friendships connecting the two communities

2. **Distribution shape:** Most cuts fall between 7-10, showing that random contractions usually don't find the optimal split

3. **Why more iterations matter:** With only 16% success rate per run, we need many iterations to confidently find the minimum cut in larger graphs

---

## Summary Table

| Graph | Nodes | Edges | Min Cut | Iterations | Time |
|-------|-------|-------|---------|------------|------|
| Small Graph | 6 | 8 | 2 | 100 | <1 sec |
| Twitter Network | 200 | 1,340 | 5 | 500 | ~5 sec |

---

## How to Run

```bash
# Activate virtual environment
source venv/bin/activate

# Run the algorithm
python karger_min_cut.py
```

This will:
- Run the algorithm on both graphs
- Print step-by-step output for the small graph
- Generate all 4 PNG visualizations
- Display a summary table of results

---

## Files

| File | Description |
|------|-------------|
| `karger_min_cut.py` | Main Python implementation |
| `small_graph.png` | Visualization of 6-node test graph |
| `small_results.png` | Histogram of results (small graph) |
| `twitter_graph.png` | Visualization of Twitter network |
| `twitter_results.png` | Histogram of results (Twitter) |
| `README.md` | This documentation |

---

*CSCI 4300 - Computer and Complexity - Group Zootopia*
