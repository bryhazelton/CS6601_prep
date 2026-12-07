from graph import Graph
from frontier import Queue

def traverse(graph, start):
    
    frontier = Queue()
    visited = set()
    traversal_order = []
    
    #initialize frontier and visited set
    frontier.enqueue(start)
    visited.add(start)
    
    #implement the traversal loop
    while not frontier.is_empty():
        current = frontier.dequeue()
        traversal_order.append(current)
        
        neighbors = sorted(graph.neighbors(current))
        
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                frontier.enqueue(neighbor)
            
    return traversal_order

g = Graph()

g.add_edge("A", "B", 2)
g.add_edge("A", "C", 4)
g.add_edge("B", "C", 1)
g.add_edge("B", "D", 7)
g.add_edge("C", "E", 3)
g.add_edge("D", "E", 2)

start = next(iter(g.adjacency))
result = traverse(g, start)
print(result)
print(traverse(g, "A"))
print(traverse(g, "B"))
print(traverse(g, "E"))