# Optimal Algebraic Breadth-First Search for Sparse Graphs using GRASP

 This project is an implementation and extension of the concepts presented in the paper "Optimal Algebraic Breadth-First Search for Sparse Graphs." We replace the traditional BFS approach with the **GRASP (Greedy Randomized Adaptive Search Procedure)** metaheuristic to find optimal paths in sparse graphs.

## Abstract

In this project, we adapt the GRASP metaheuristic—a multi-start, randomized greedy algorithm—to efficiently traverse sparse graphs. Our goal is to leverage GRASP's superior exploratory capabilities to enhance search performance. We implement and optimize the algorithm, integrating techniques from the reference paper to reduce computational overhead. The project also features an ML/DL model to intelligently guide the search process and a graphical user interface (GUI) to visualize the graph traversal in real-time.

##  Core Objectives

* **Implement GRASP:** Replace the standard BFS-based search with the GRASP metaheuristic.
* **Optimize for Sparse Graphs:** Adapt GRASP using algebraic optimization techniques to improve performance and reduce redundancy.
* **Performance Analysis:** Benchmark the optimized GRASP algorithm against standard BFS and an unoptimized GRASP implementation.
* **ML-Enhanced Search:** Integrate a simple Machine Learning model (e.g., Decision Tree or a small Neural Network) to dynamically guide GRASP toward better solutions.
* **Interactive Visualization:** Develop a GUI to provide an intuitive and interactive demonstration of the traversal process.

##  How It Works

GRASP operates as a multi-start metaheuristic that combines a greedy randomized construction phase with a local search improvement phase. For each iteration, it builds a solution by selecting candidates from a restricted list, guided by a greedy function and controlled randomness. This approach allows for a broader exploration of the solution space, making it highly effective for complex optimization problems, especially in sparse environments where only a reduced subset of active nodes needs consideration.

##  Applications and Challenges

### Applications
This GRASP-based method is highly applicable in real-world scenarios involving large, sparse graphs, such as:
* Network design and routing
* Logistics and scheduling
* Resource allocation and optimization

### Challenges
* Efficiently adapting the GRASP algorithm for sparse graph data structures.
* Integrating ML model predictions into the search loop without creating significant overhead.
* Balancing search diversification (exploration) with solution quality (exploitation).
* Developing a responsive GUI capable of visualizing large, complex graphs.

##  Getting Started

### Prerequisites
- Python 3.8+
- [List other prerequisites like specific libraries, e.g., NumPy, NetworkX, PyTorch]

### Installation
1.  Clone the repository:
    ```sh
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    ```
2.  Navigate to the project directory:
    ```sh
    cd your-repository-name
    ```
3.  Install the required packages:
    ```sh
    pip install -r requirements.txt
    ```

### Usage
Run the main application with the following command:
```sh
python main.py
```

## Team - Group G6

* **A Sai Teja** – S20230010011
* **Donil Jaison** – S20230010074
* **M Jaswanth** – S20230010145

## Reference

This work is based on the research presented in the following paper:
> P. Burkhardt, "Optimal Algebraic Breadth-First Search for Sparse Graphs," in *Proceedings of the 26th ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (PPoPP '21)*, pp. 20–31, 2021, doi: 10.1145/3446216.