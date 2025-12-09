"""
Name: Christian Okyere
Project: 5
Date: 04/07/2025
File Description: A program to process eight years of Reddit comments using multiprocessing
to improve performance
"""

import os
import re
import time
from collections import Counter
from multiprocessing import Pool, cpu_count

def process_file(file_path):

    start = time.time()
    word_counter, total_words = Counter(), 0

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                words = re.findall(r"\b[\w']+\b", line.lower())
                word_counter.update(words)
                total_words += len(words)
    except Exception:
        return file_path, Counter(), 0, 0.0

    return file_path, word_counter, total_words, time.time() - start

def main():
    base_dir = os.path.dirname(__file__)
    files = [f"reddit_comments_{y}.txt" for y in range(2008, 2016)]
    file_paths = [os.path.join(base_dir, "Reddit Comments", f) for f in files]

    print(f"Running on {cpu_count()} CPU cores\n")
    start_all = time.time()
    performance = {}

    with Pool(cpu_count()) as pool:
        results = pool.map(process_file, file_paths)

    for file_path, word_counter, total_words, duration in results:
        fname = os.path.basename(file_path)
        print(f"Processed {fname} in {duration:.2f}s | Total words: {total_words}")
        print("-" * 60)
        performance[fname] = duration

    total_time = time.time() - start_all
    print(f"\nTotal Time Taken: {total_time:.2f}s")
    return performance, total_time

if __name__ == "__main__":
    main()
