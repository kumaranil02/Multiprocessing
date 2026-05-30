from multiprocessing import Process      
import time


def check_value_in_list(x):
    for i in range(10**8):
       i in x

num_processes = 4
comparison_list = [1,2,3]

start_time = time.time()

processes = []
for i in range(num_processes):
    p = Process(target=check_value_in_list, args=(comparison_list,))
    processes.append(p)

for p in processes              :
    p.start()

for p in processes:
    p.join()

print(f"Total time taken: {time.time() - start_time:.2f} seconds")