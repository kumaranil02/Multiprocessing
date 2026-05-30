from multiprocessing import Pool, cpu_count
from functools import partial

def square(x,y):
    return x ** y


if __name__ == "__main__":
    numprocesses = 4

    comparision_list = [1,2,3]
    power = 4
    power_list = [4,5,6]
    num_cpu_to_use = max(1, cpu_count()-1)

    print(f"Using {num_cpu_to_use} out of {cpu_count()} CPUs for multiprocessing.")

    
    with Pool(num_cpu_to_use) as mp_pool:
        results = mp_pool.starmap(square, zip(comparision_list, power_list))
        
    print(results)
