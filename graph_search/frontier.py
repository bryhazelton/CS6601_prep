from collections import deque

class Queue:
    
    def __init__(self):
        self.queue = deque()
        
    def enqueue(self, node):
        self.queue.append(node)
    
    def dequeue(self):
        item = self.queue.popleft()
        return item
    
    def is_empty(self):
       return not bool(self.queue)
    
    def size(self):
        return len(self.queue)
    
    def peek(self):
        return self.queue[0]
    
    