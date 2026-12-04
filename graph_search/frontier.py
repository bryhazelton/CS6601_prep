from collections import deque

class Queue: #FIFO
    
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

class Stack(): #LIFO
    
    def __init__(self):
        self.stack = []
        
    def push(self, node):
        self.stack.append(node)
    
    def pop(self):
        return self.stack.pop()
    
    def is_empty(self):
        return not bool(self.stack)
    
    def size(self):
        return len(self.stack)
    
    def peek(self):
        return self.stack[-1]
    
s = Stack()

assert s.is_empty()

s.push("A")
s.push("B")
s.push("C")

assert s.size() == 3
assert s.peek() == "C"
assert s.size() == 3
assert s.pop() == "C"
assert s.pop() == "B"
assert s.pop() == "A"
assert s.is_empty()

print("All stack tests passed!")
    
