"""
Name: Christian Okyere
Project: 5
Date: 04/07/2025
File Description: A program to process eight years of Reddit comments serially.
"""

import os
import re
import time
from collections import Counter

def process_file(file_path):
    
    word_counter, total_words = Counter(), 0

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                words = re.findall(r"\b[\w']+\b", line.lower())
                word_counter.update(words)
                total_words += len(words)
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    
    return word_counter, total_words

def main():
    base_dir = os.path.dirname(__file__)
    files = [f"reddit_comments_{year}.txt" for year in range(2008, 2016)]
    performance = {}
    start_all = time.time()

    for fname in files:
        path = os.path.join(base_dir, "Reddit Comments", fname)
        print(f"\nProcessing {fname} ...")
        start = time.time()
        
        word_counts, total_words = process_file(path)
        
        duration = time.time() - start
        performance[fname] = duration

        print(f"Time: {duration:.2f}s | Total words: {total_words}")
        print("-" * 40)

    total_time = time.time() - start_all
    print(f"Total Time Taken: {total_time:.2f}s")

    return performance, total_time

if __name__ == "__main__":
    main()
