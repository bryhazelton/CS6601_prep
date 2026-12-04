from collections import deque
import timeit
import statistics


def timing(function):
    sizes = [100, 1000, 10000, 20000, 50000, 100000]
    
    timing_list = {}
    
    for size in sizes:
        
        list_times = timeit.repeat(
            lambda: function(size),
            repeat = 7,
            number= 10
        )
        print(size)
        list_median = statistics.median(list_times)/10
        timing_list[size] = list_median
    
    return timing_list
    
def list_queue(n):
    queue = []
    
    #insert n elements
    for i in range(n):
        queue.append(i)
    
    #remove all n elements using pop(0)
    while queue:
        queue.pop(0)
    
def deque_queue(n):
    queue = deque()
    
    #insert n elements
    for i in range(n):
        queue.append(i)
        
    while queue:
        queue.popleft()
        

# timing(list_queue)
timing(deque_queue)
        
    
    
    