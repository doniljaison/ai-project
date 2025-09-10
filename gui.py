import matplotlib
matplotlib.use('TkAgg')

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import time
from algorithms import burkhardt_bfs, grasp_traversal
from graph_utils import csr_to_networkx, create_sample_graph
from scipy.sparse import csr_matrix

class GraphApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Algorithm Visualizer")

        self.A_csr = create_sample_graph()  # Default graph

        # Control Panel
        control_frame = ttk.Frame(root)
        control_frame.pack(side=tk.TOP, fill=tk.X)

        self.algo_var = tk.StringVar(value="bfs")
        ttk.Radiobutton(control_frame, text="Burkhardt BFS", variable=self.algo_var, value="bfs").pack(side=tk.LEFT)
        ttk.Radiobutton(control_frame, text="GRASP", variable=self.algo_var, value="grasp").pack(side=tk.LEFT)

        ttk.Button(control_frame, text="Run Algorithm", command=self.run_algorithm).pack(side=tk.LEFT)
        ttk.Button(control_frame, text="Load Graph File", command=self.load_graph_from_file).pack(side=tk.LEFT)

        # Canvas
        self.figure = plt.Figure(figsize=(6, 6))
        self.canvas = FigureCanvasTkAgg(self.figure, master=root)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Output Box
        self.output = tk.Text(root, height=4)
        self.output.pack(side=tk.BOTTOM, fill=tk.X)

    def run_algorithm(self):
        self.figure.clf()
        ax = self.figure.add_subplot(111)
        G = csr_to_networkx(self.A_csr)
        pos = nx.spring_layout(G)
        source = 0

        if self.algo_var.get() == "bfs":
            self.output.delete(1.0, tk.END)
            visited_nodes = []
            distances = self.bfs_with_animation(self.A_csr, source, pos, G, ax, visited_nodes)
            self.output.insert(tk.END, f"Distances: {distances}")
        else:
            path = grasp_traversal(self.A_csr, source)
            self.output.delete(1.0, tk.END)
            self.output.insert(tk.END, f"Path: {path}")
            nx.draw(G, pos, ax=ax, with_labels=True, node_color='lightblue')
            nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='red', ax=ax)
            nx.draw_networkx_edges(G, pos, edgelist=list(zip(path[:-1], path[1:])), edge_color='red', width=2, ax=ax)
            self.canvas.draw()

    def bfs_with_animation(self, A_csr, source, pos, G, ax, visited_nodes):
        n = A_csr.shape[0]
        visited = np.zeros(n, dtype=bool)
        distance = np.full(n, -1, dtype=int)

        visited[source] = True
        distance[source] = 0
        frontier = [source]

        while frontier:
            next_frontier = []
            for u in frontier:
                visited_nodes.append(u)
                ax.clear()
                nx.draw(G, pos, ax=ax, with_labels=True, node_color='lightblue')
                nx.draw_networkx_nodes(G, pos, nodelist=visited_nodes, node_color='red', ax=ax)
                self.canvas.draw()
                self.root.update()
                time.sleep(0.5)

                neighbors = A_csr.indices[A_csr.indptr[u]:A_csr.indptr[u+1]]
                for v in neighbors:
                    if not visited[v]:
                        visited[v] = True
                        distance[v] = distance[u] + 1
                        next_frontier.append(v)
            frontier = next_frontier
        return distance

    def load_graph_from_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if not path:
            return
        try:
            with open(path, 'r') as f:
                edges = []
                for line in f:
                    parts = line.strip().split()
                    if len(parts) == 2:
                        u, v = map(int, parts)
                        edges.append((u, v))
            nodes = max(max(u, v) for u, v in edges) + 1
            rows, cols = zip(*edges)
            self.A_csr = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(nodes, nodes))
            messagebox.showinfo("Graph Loaded", f"Loaded graph with {nodes} nodes and {len(edges)} edges.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load graph: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = GraphApp(root)
    root.mainloop()
