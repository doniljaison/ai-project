"""
Optimal Algebraic BFS (Burkhardt) + GRASP Adaptation for Sparse Graphs
Author: Your Name
"""
import numpy as np
from scipy.sparse import csr_matrix
from collections import deque
import matplotlib.pyplot as plt
import networkx as nx
import random

# ---------------------------
# 1. Burkhardt's Optimal BFS
# ---------------------------

def burkhardt_bfs(A_csr: csr_matrix, source: int):
    """
    Implements the optimal algebraic BFS from Burkhardt's paper.
    Uses CSR format for efficient sparse matrix operations.
    
    Args:
        A_csr: Adjacency matrix in Compressed Sparse Row format
        source: Starting node for BFS
        
    Returns:
        Array of distances from source node
    """
    n = A_csr.shape[0]
    visited = np.zeros(n, dtype=bool)
    distance = np.full(n, -1, dtype=int)
    
    # Initialize with source node
    visited[source] = True
    distance[source] = 0
    frontier = [source]
    
    while frontier:
        next_frontier = []
        for u in frontier:
            # Get neighbors using CSR structure
            start_ptr = A_csr.indptr[u]
            end_ptr = A_csr.indptr[u+1]
            neighbors = A_csr.indices[start_ptr:end_ptr]
            
            for v in neighbors:
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    next_frontier.append(v)
        frontier = next_frontier
        
    return distance

# ---------------------------
# 2. GRASP Adaptation
# ---------------------------

def grasp_traversal(A_csr: csr_matrix, source: int, iterations: int = 10, alpha: float = 0.3):
    """
    GRASP-based graph traversal with Burkhardt-inspired masking
    
    Args:
        A_csr: Adjacency matrix in CSR format
        source: Starting node
        iterations: Number of GRASP iterations
        alpha: Top percentage for Restricted Candidate List (RCL)
        
    Returns:
        Best found path (list of nodes)
    """
    n = A_csr.shape[0]
    best_path = []
    
    for _ in range(iterations):
        visited = np.zeros(n, dtype=bool)
        current_path = [source]
        visited[source] = True
        current_node = source
        
        while True:
            # Get active neighbors using Burkhardt's masking
            neighbors = A_csr.indices[A_csr.indptr[current_node]:A_csr.indptr[current_node+1]]
            active_neighbors = [v for v in neighbors if not visited[v]]
            
            if not active_neighbors:
                break  # No more nodes to explore
                
            # Greedy evaluation: Node with most unvisited neighbors
            greedy_scores = {
                v: len(A_csr.indices[A_csr.indptr[v]:A_csr.indptr[v+1]])
                for v in active_neighbors
            }
            
            # Build Restricted Candidate List (RCL)
            sorted_nodes = sorted(greedy_scores.items(), key=lambda x: -x[1])
            cutoff = max(1, int(len(sorted_nodes) * alpha))
            rcl = [v for v, _ in sorted_nodes[:cutoff]]
            
            # Randomized selection
            current_node = random.choice(rcl)
            visited[current_node] = True
            current_path.append(current_node)
            
        # Update best solution
        if len(current_path) > len(best_path):
            best_path = current_path.copy()
            
    return best_path

# ---------------------------
# 3. Test Case & Visualization
# ---------------------------

def create_sample_graph():
    """Create a simple sparse graph for testing"""
    edges = [
        (0, 1), (0, 2),
        (1, 3),
        (2, 3), (2, 4),
        (3, 4)
    ]
    n_nodes = 5
    rows, cols = zip(*edges)
    data = np.ones(len(rows), dtype=int)
    return csr_matrix((data, (rows, cols)), shape=(n_nodes, n_nodes))

def visualize_graph(A_csr, path):
    """Visualize graph with highlighted path"""
    G = nx.DiGraph()
    G.add_edges_from(zip(*A_csr.nonzero()))
    
    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color='lightblue')
    
    # Highlight path
    path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
    nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='red')
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2)
    plt.show()

# ---------------------------
# Main Execution
# ---------------------------

if __name__ == "__main__":
    # Create sample graph
    A_csr = create_sample_graph()
    
    # Run Burkhardt's BFS
    bfs_distances = burkhardt_bfs(A_csr, source=0)
    print("Burkhardt BFS Distances:", bfs_distances)
    
    # Run GRASP traversal
    grasp_path = grasp_traversal(A_csr, source=0, iterations=5)
    print("GRASP Path:", grasp_path)
    
    # Visualize results
    visualize_graph(A_csr, grasp_path)