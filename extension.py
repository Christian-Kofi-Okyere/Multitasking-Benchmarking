"""
Name: Christian Okyere
Project: 5
Date: 04/07/2025
File Description: This program implements and compares parallel merge sort and quicksort
                using multiprocessing for performance evaluation across varying data sizes.
"""

import time
import numpy as np
import pandas as pd
import multiprocessing as mp
import matplotlib.pyplot as plt

# Sorting Algos

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def parallel_merge_sort(arr):
    if len(arr) <= 1000:
        return merge_sort(arr)

    mid = len(arr) // 2
    with mp.Pool(2) as pool:
        left, right = pool.map(merge_sort, [arr[:mid], arr[mid:]])
    return merge(left, right)


def evaluate_algorithms(data_sizes, num_trials=3):
    results = []

    for size in data_sizes:
        for trial in range(num_trials):
            arr = np.random.randint(0, 10**6, size).tolist()

            start = time.time()
            quicksort(arr.copy())
            quick_time = time.time() - start

            start = time.time()
            parallel_merge_sort(arr.copy())
            merge_time = time.time() - start

            results.append({
                'size': size,
                'quicksort': quick_time,
                'parallel_merge_sort': merge_time
            })

    return pd.DataFrame(results)

# plots
def plot_results(df):
    grouped = df.groupby('size').mean().reset_index()

    plt.figure(figsize=(10, 6))
    plt.plot(grouped['size'], grouped['quicksort'], label='Quicksort', marker='o')
    plt.plot(grouped['size'], grouped['parallel_merge_sort'], label='Parallel Merge Sort', marker='x')
    plt.xlabel('Array Size')
    plt.ylabel('Average Execution Time (s)')
    plt.title('Quicksort vs Parallel Merge Sort Performance')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('sort_comparison.png')
    plt.close()


def main():
    sizes = [1000, 5000, 10000, 50000, 100000]
    df = evaluate_algorithms(sizes)
    df.to_csv('sort_benchmark.csv', index=False)
    plot_results(df)
    print("Benchmark complete. Results saved.")

if __name__ == '__main__':
    main()
