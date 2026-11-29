import csv
import random
import time


def load_data(filename="data.csv"):
    """Loads numeric values from a CSV file into a list of integers."""
    data = []
    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader)  
            for row in reader:
                if row:
                    data.append(int(row[0]))
        return data
    except FileNotFoundError:
        print(f"Error: '{filename}' could not be found.")
        return []
    except ValueError:
        print(f"Error: '{filename}' contains non-numeric data.")
        return []


def linear_search(data, target):
    """Searches for target one item at a time. Returns index if found, else -1."""
    for index in range(len(data)):
        if data[index] == target:
            return index
    return -1


def binary_search(data, target):
    """Searches sorted data by repeatedly dividing the search range in half."""
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def bubble_sort(data):
    """Sorts a copy of the list by repeatedly comparing and swapping adjacent elements."""
    arr = data.copy()
    n = len(arr)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr


def measure_sort_time(data):
    """Measures elapsed time for Bubble Sort and Python's built-in sorted()."""
    start_bubble = time.perf_counter()
    bubble_sort(data)
    end_bubble = time.perf_counter()
    bubble_time = end_bubble - start_bubble

    start_builtin = time.perf_counter()
    sorted(data)
    end_builtin = time.perf_counter()
    builtin_time = end_builtin - start_builtin

    return bubble_time, builtin_time


def display_results(comparison_results):
    """Displays formatted sorting performance results across dataset sizes."""
    print("\n--- Dataset Size Comparison ---")
    for size, bubble_time, builtin_time in comparison_results:
        print(f"Dataset Size: {size}")
        print(f"Bubble Sort: {bubble_time:.6f} seconds")
        print(f"Built-In Sort: {builtin_time:.6f} seconds\n")


def save_results(comparison_results, filename="results.txt"):
    """Writes major performance results to results.txt (Requirement 10)."""
    with open(filename, mode="w", encoding="utf-8") as file:
        file.write("Searching and Sorting Performance Results\n\n")
        for size, bubble_time, builtin_time in comparison_results:
            file.write(f"Dataset Size: {size}\n")
            file.write(f"Bubble Sort: {bubble_time:.6f} seconds\n")
            file.write(f"Built-In Sort: {builtin_time:.6f} seconds\n\n")
    print(f"Performance results saved to '{filename}'.")


def main():
    """Main execution flow for the Searching and Sorting Performance Analyzer."""
    
    original_data = load_data("data.csv")
    if not original_data:
        return

    print("Searching and Sorting Performance Analyzer\n")
    print(f"Records Loaded: {len(original_data)}")
    print(f"Minimum Value: {min(original_data)}")
    print(f"Maximum Value: {max(original_data)}")
    print("\nSample Original Data:")
    print(*original_data[:10])

    
    try:
        target = int(input("\nEnter a value to search for: "))
    except ValueError:
        print("Invalid input. Defaulting search target to the first item in the dataset.")
        target = original_data[0]

    start_lin = time.perf_counter()
    lin_idx = linear_search(original_data, target)
    lin_time = time.perf_counter() - start_lin

    print("\nLinear Search:")
    if lin_idx != -1:
        print(f"{target} was found at index {lin_idx} ({lin_time:.6f} seconds).")
    else:
        print(f"{target} was not found ({lin_time:.6f} seconds).")

   
    bubble_sorted = bubble_sort(original_data)
    builtin_sorted = sorted(original_data)

    print("\nBubble Sort Sample:")
    print(*bubble_sorted[:10])
    print("Built-In Sort Sample:")
    print(*builtin_sorted[:10])

    start_bin = time.perf_counter()
    bin_idx = binary_search(builtin_sorted, target)
    bin_time = time.perf_counter() - start_bin

    print("\nBinary Search:")
    if bin_idx != -1:
        print(f"{target} was found at sorted index {bin_idx} ({bin_time:.6f} seconds).")
    else:
        print(f"{target} was not found ({bin_time:.6f} seconds).")

   
    random.seed(42)
    small_data = [random.randint(1, 10000) for _ in range(100)]
    medium_data = [random.randint(1, 10000) for _ in range(500)]
    large_data = [random.randint(1, 10000) for _ in range(1000)]

    comparison_results = []
    for dataset in [small_data, medium_data, large_data]:
        b_time, py_time = measure_sort_time(dataset)
        comparison_results.append((len(dataset), b_time, py_time))

    display_results(comparison_results)

    
    save_results(comparison_results, "results.txt")


if __name__ == "__main__":
    main()
