import timeit
import statistics
import pandas as pd
import matplotlib.pyplot as plt



def timing(function):
    
    sizes =[100, 1000, 10000, 20000, 50000, 100000]
    
    timing_list = {}
    
    for size in sizes:
        
        print(size)
        
        numbers = range(size)
        num_list = function(numbers)
        target = size-1
        
        list_times = timeit.repeat(
            lambda: target in num_list,
            repeat=7,
            number=1000
        )
            
        list_median = statistics.median(list_times)/1000
        timing_list[size] = list_median
        
    return timing_list

"""Example of List lookup"""            
def list_membership(n):
    
    # l_list = []
    
    # for i in range(n):
    #     l_list.append(i)
    
    numbers = range(n) 
    l_list = list(numbers)
    
    return n-1 in l_list
        
"""Example of Set lookup"""
def set_membership(n):
    
    # s_set = set()
    
    # for i in range(n):
    #     s_set.add(i)
    
    numbers = range(n)
    s_set = set(numbers)
    
    return n-1 in s_set

num_list = timing(list)
num_set = timing(set)

list_df = pd.DataFrame(list(num_list.items()), columns=['Input Size', 'List time'])
set_df = pd.DataFrame(list(num_set.items()), columns=['Input Size', 'Set time'])

results = pd.merge(list_df, set_df, on='Input Size')
results['Time Saved'] = results['List time'] - results['Set time']
results['Speedup'] = results['List time']/results['Set time']
results['Runtime Reduction (%)'] = (results['Time Saved']/results['List time']) * 100

# print(results.to_string(index=False))

fig, ax = plt.subplots(figsize=(8,4))

ax.loglog(list_df['Input Size'], list_df['List time'], marker= 'o', label= "List Queue")
ax.loglog(set_df['Input Size'], set_df['Set time'], marker= 'o', label= "Set Queue")
ax.set_title("Comparison between List Queue and Set Queue (Log)")
ax.set_xlabel('Input Size (n)')
ax.set_ylabel('Execution Time (seconds)')
ax.legend()
ax.grid(True, which='both', alpha=0.3)

fig.tight_layout()
fig.savefig('membership_comparison_log.png', dpi = 300)

plt.show()


    



