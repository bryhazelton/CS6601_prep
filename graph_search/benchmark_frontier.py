from collections import deque
import timeit
import statistics
import pandas as pd
import matplotlib.pyplot as plt


def timing(function):
    sizes = [100, 1000, 10000, 20000, 50000, 100000]
    
    
    timing_list = {}
    
    for size in sizes:
        
        print(size)
        
        list_times = timeit.repeat(
            lambda: function(size),
            repeat = 7,
            number= 10
        )
       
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
        

lq = timing(list_queue)
deq = timing(deque_queue)

lq_df = pd.DataFrame(list(lq.items()), columns=['Input Size', 'List time'])
deq_df = pd.DataFrame(list(deq.items()), columns=['Input Size', 'Deque time'])

results = pd.merge(lq_df, deq_df, on='Input Size')
results['Time Saved'] = results['List time'] - results['Deque time']
results['Speedup'] = results['List time']/results['Deque time']
results['Runtime Reduction (%)'] = (results['Time Saved']/results['List time']) * 100

# print(results.to_string(index=False))

"""Standard Plot"""
fig, ax = plt.subplots(figsize = (8, 4))

lq_df.plot(x = 'Input Size', y= 'List time', ax=ax, label= 'List Queue', marker= 'o')
deq_df.plot(x = 'Input Size', y= 'Deque time', ax=ax,  label= 'Deque Queue', marker= 'o')

ax.set_title("Comparison between List Queue and Deque Queue")
ax.set_xlabel("Input Size (n)")
ax.set_ylabel("Execution Time (seconds)")
ax.grid(True)

fig.tight_layout()
fig.savefig('queue_comparison.png', dpi = 300)

# plt.show()

"""Log-Log Plot"""

fig, ax = plt.subplots(figsize=(8,4))

ax.loglog(lq_df['Input Size'], lq_df['List time'], marker= 'o', label= "List Queue")
ax.loglog(deq_df['Input Size'], deq_df['Deque time'], marker= 'o', label= "Deque Queue")
ax.set_title("Comparison between List Queue and Deque Queue (Log)")
ax.set_xlabel('Input Size (n)')
ax.set_ylabel('Execution Time (seconds)')
ax.legend()
ax.grid(True, which='both', alpha=0.3)

fig.tight_layout()
fig.savefig('queue_comparison_log.png', dpi = 300)

plt.show()

        
    
    
    