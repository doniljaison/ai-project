import numpy as np
from scipy.sparse import csr_matrix
import random

def burkhardt_bfs(A_csr: csr_matrix, source: int):
    """Burkhardt's optimal BFS implementation"""
    n = A_csr.shape[0]
    visited = np.zeros(n, dtype=bool)
    distance = np.full(n, -1, dtype=int)
    
    visited[source] = True
    distance[source] = 0
    frontier = [source]
    
    while frontier:
        next_frontier = []
        for u in frontier:
            neighbors = A_csr.indices[A_csr.indptr[u]:A_csr.indptr[u+1]]
            for v in neighbors:
                if not visited[v]:
                    visited[v] = True
                    distance[v] = distance[u] + 1
                    next_frontier.append(v)
        frontier = next_frontier
    return distance

def grasp_traversal(A_csr: csr_matrix, source: int, iterations=10, alpha=0.3):
    """GRASP-based path finding"""
    n = A_csr.shape[0]
    best_path = []
    
    for _ in range(iterations):
        visited = np.zeros(n, dtype=bool)
        current_path = [source]
        visited[source] = True
        current_node = source
        
        while True:
            neighbors = A_csr.indices[A_csr.indptr[current_node]:A_csr.indptr[current_node+1]]
            active = [v for v in neighbors if not visited[v]]
            if not active: break
                
            scores = {v: len(A_csr.indices[A_csr.indptr[v]:A_csr.indptr[v+1]]) for v in active}
            sorted_nodes = sorted(scores.items(), key=lambda x: -x[1])
            rcl = [v for v, _ in sorted_nodes[:max(1, int(len(sorted_nodes)*alpha))]]  # ✅ fixed here
            
            current_node = random.choice(rcl)
            visited[current_node] = True
            current_path.append(current_node)
            
        if len(current_path) > len(best_path):
            best_path = current_path.copy()
    return best_path
