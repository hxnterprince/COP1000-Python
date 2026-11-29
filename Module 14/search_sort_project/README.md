# Searching and Sorting Performance Analyzer

# Description
This Python application loads a numeric dataset from `data.csv`, lets the user search for a specific number using both linear search and binary search, sorts the numbers using both a custom bubble sort and Python's built-in sorting method, and benchmarks how fast each sorting algorithm runs as the dataset grows from 100 to 1,000 values. It saves the final benchmark report to `results.txt`.

# Searching Algorithms
- **Linear Search**: Checks every value in the list one by one from start to finish until it finds the target value or reaches the end of the list. It works on unsorted data, though it gets slower as the list grows.
- **Binary Search**: Repeatedly cuts a **sorted** list in half by comparing the target to the middle element and discarding whichever half cannot contain the target. Because it eliminates half of the remaining items on each step, it finds items much faster than linear search on large datasets.

# Sorting Algorithms
- **Bubble Sort**: Steps through the list repeatedly, comparing neighboring values and swapping them whenever they are out of order until the entire list is sorted.
- **Python's Built-In Sorting Method (`sorted()`)**: Uses Timsort, a highly optimized hybrid sorting algorithm built into Python in C that combines merge sort and insertion sort to sort data with far fewer comparisons and swaps.

# Performance Comparison
- **Which sorting method was faster?** Python's built-in `sorted()` method was dramatically faster across every dataset size (for example, `0.000137` seconds vs. `0.061377` seconds on 1,000 items—over 400 times faster).
- **What happened to bubble sort as the dataset became larger?** Bubble sort slowed down rapidly as the dataset grew. Increasing the dataset size by 10x (from 100 to 1,000 items) caused bubble sort's runtime to increase by roughly 100x (`0.000500` seconds to `0.061377` seconds).

# Complexity Analysis
- **Why does binary search require sorted data?** Binary search decides whether to search the left half or right half by checking if the target is smaller or larger than the middle value. Without sorted order, there is no guarantee which half contains the target.
- **Why might binary search be preferable to linear search for a large sorted dataset?** On a large sorted list (such as 1,000 or 1,000,000 items), linear search might have to check every single item one by one, whereas binary search cuts the search space in half each step and finishes in at most ~10–20 steps.
- **What does algorithm efficiency mean in your own words?** Algorithm efficiency describes how well a method's time and work scale as the amount of input data grows. Two algorithms can produce the exact same correct answer, but an efficient algorithm avoids unnecessary repeated comparisons so it stays fast even on large datasets.

# How to Run the Program
1. Make sure Python 3 is installed on your computer.
2. Ensure `main.py` and `data.csv` are saved inside the `search_sort_project` folder.
3. Open a terminal or command prompt inside `search_sort_project` and run:
   ```bash
   python main.py
   ```
4. When prompted, enter an integer to search for. The program will display search results, sorted samples, and timing benchmarks, and will generate `results.txt`.

# Python Concepts Used
- **File Handling & CSV Processing**: Used `open()` and `csv.reader` to load numeric records from `data.csv` and write performance results to `results.txt`.
- **Lists & Slicing**: Stored numeric datasets in Python lists, copied lists with `.copy()`, and displayed previews using list slicing (`[:10]`).
- **Loops & Conditional Statements**: Used nested `for` loops in bubble sort, `while` loops in binary search, and `if/elif/else` logic for comparisons.
- **Functions**: Organized code into modular functions (`load_data`, `linear_search`, `binary_search`, `bubble_sort`, `measure_sort_time`, `display_results`, `save_results`, and `main`).
- **Timing Program Operations**: Used `time.perf_counter()` to accurately measure algorithm execution times in seconds.
- **Exception Handling**: Used `try...except` blocks to safely handle missing files (`FileNotFoundError`) and invalid user inputs (`ValueError`).
