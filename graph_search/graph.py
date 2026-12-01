from itertools import pairwise
import timeit
import statistics

class Graph:
    
    def __init__(self):
        self.adjacency = {}
        
    def add_node(self, node):
        self.adjacency.setdefault(node, {})
    
    def add_edge(self, u, v, weight):
        self.add_node(u)
        self.add_node(v)
        self.adjacency[u][v] = weight
        self.adjacency[v][u] = weight
    
    def neighbors(self, node):
        
        return self.adjacency[node].keys()
        
    def get_edge_weight(self, u, v):
        
        return self.adjacency[u][v]
    
    def path_cost(self, path):
        path_cost = 0
        for i in range(len(path)-1):
            path_cost += self.get_edge_weight(path[i], path[i+1])
            
        return path_cost
    
    def path_cost_zip(self, path):
        return sum(
            self.get_edge_weight(u, v)
            for u, v in zip(path, path[1:])
    )
        
    

    def path_cost_pairwise(self, path):
        return sum(
            self.get_edge_weight(u, v)
            for u, v in pairwise(path)
        )
            
    
    
    
    
    
    
if __name__== "__main__":
    
    # g = Graph()
    # g.add_node("A")
    # g.add_node("B")
    # g.add_node("C")
    
    # g.add_edge("A", "B", 2)
    # g.add_edge("A", "C", 4)
    # g.add_edge("B", "C", 1)
    
    # # print(g.adjacency)
    # # print(g.get_edge_weight("A", "B"))
    # # print(g.get_edge_weight("B", "A"))
    # # print(g.get_edge_weight("A", "C"))
    # # print(g.get_edge_weight("B", "C"))
    
    # print(g.path_cost(path = ["A"]))
    
    g = Graph()

    g.add_edge("A", "B", 2)
    g.add_edge("A", "C", 4)
    g.add_edge("B", "C", 1)
    g.add_edge("B", "D", 7)
    g.add_edge("C", "E", 3)
    g.add_edge("D", "E", 2)

    # assert g.path_cost(["A", "B"]) == 2
    # assert g.path_cost(["A", "C", "E"]) == 7
    # assert g.path_cost(["A", "B", "C", "E"]) == 6
    # assert g.path_cost(["A", "B", "D", "E"]) == 11
    # assert g.path_cost(["A"]) == 0

    # print("All tests passed!")
    
    

    # path = ["A", "B", "C", "E"]
    path = ["A", "B"] * 500

    # for method in [
    #     g.path_cost,
    #     g.path_cost_zip,
    #     g.path_cost_pairwise
    # ]:
    #     elapsed = timeit.timeit(
    #         lambda: method(path),
    #         number=1000
    #     )

    #     print(method.__name__, elapsed)
        
    

    for method in [
        g.path_cost,
        g.path_cost_zip,
        g.path_cost_pairwise
    ]:
        results = timeit.repeat(
            lambda: method(path),
            repeat=7,
            number=10_000
        )

        print(method.__name__)
        print("Min:", min(results) / 10_000)
        print("Median:", statistics.median(results) / 10_000)