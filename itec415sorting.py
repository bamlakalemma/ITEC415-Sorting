import random
import time
import sys
import copy

sys.setrecursionlimit(10000)

# ===================== SORTING ALGORITHMS =====================

def bubble_sort(arr):
    a = arr.copy()
    comparisons = swaps = 0
    n = len(a)

    for i in range(n):
        for j in range(n - i - 1):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
    return a, comparisons, swaps


def insertion_sort(arr):
    a = arr.copy()
    comparisons = swaps = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            comparisons += 1
            a[j + 1] = a[j]
            swaps += 1
            j -= 1
        a[j + 1] = key
    return a, comparisons, swaps


def selection_sort(arr):
    a = arr.copy()
    comparisons = swaps = 0

    for i in range(len(a)):
        min_idx = i
        for j in range(i + 1, len(a)):
            comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
        swaps += 1
    return a, comparisons, swaps


def quick_sort(arr):
    a = arr.copy()
    comparisons = swaps = 0

    n = len(a)
    if n <= 1:
        return a, comparisons, swaps

    stack = [(0, n - 1)]

    while stack:
        low, high = stack.pop()

    
        while low < high:
            pivot_index = random.randint(low, high)
            if pivot_index != high:
                a[pivot_index], a[high] = a[high], a[pivot_index]
                swaps += 1
            pivot = a[high]

            i = low - 1
            for j in range(low, high):
                comparisons += 1
                if a[j] <= pivot:
                    i += 1
                    if i != j:
                        a[i], a[j] = a[j], a[i]
                        swaps += 1


            if (i + 1) != high:
                a[i + 1], a[high] = a[high], a[i + 1]
                swaps += 1

            pi = i + 1

            left_size = pi - 1 - low
            right_size = high - (pi + 1)

            if left_size > right_size:
                if low < pi - 1:
                    stack.append((low, pi - 1))
                low = pi + 1
            else:
                if pi + 1 < high:
                    stack.append((pi + 1, high))
                high = pi - 1

    return a, comparisons, swaps


def merge_sort(arr):
    comparisons = 0

    def merge(left, right):
        nonlocal comparisons
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def ms(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        return merge(ms(a[:mid]), ms(a[mid:]))

    sorted_arr = ms(arr.copy())
    return sorted_arr, comparisons, 0


def heap_sort(arr):
    a = arr.copy()
    comparisons = swaps = 0

    def heapify(n, i):
        nonlocal comparisons, swaps
        largest = i
        l, r = 2 * i + 1, 2 * i + 2

        if l < n:
            comparisons += 1
            if a[l] > a[largest]:
                largest = l
        if r < n:
            comparisons += 1
            if a[r] > a[largest]:
                largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            swaps += 1
            heapify(n, largest)

    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        swaps += 1
        heapify(i, 0)

    return a, comparisons, swaps


# ===================== TEST DATA =====================

def generate_data(size, data_type):
    if data_type == "Random":
        return [random.randint(1, 10000) for _ in range(size)]
    if data_type == "Sorted":
        return list(range(size))
    if data_type == "Reverse":
        return list(range(size, 0, -1))


# ===================== FORMATTING FUNCTIONS =====================

def format_number(num):
    """Format numbers with commas for thousands"""
    return f"{num:,}"


def print_table_header(algorithm_name, team_member):
    """Print the table header"""
    print("\n" + "=" * 90)
    print(f"{algorithm_name.upper()} TESTING RESULTS")
    print(f"Team Member: {team_member}")
    print("=" * 90)
    print(f"{'Test Size':<20} {'Data Type':<12} {'Time (ms)':<12} {'Comparisons':<15} {'Swaps':<15} {'Sorted'}")
    print("-" * 90)


def print_table_row(size_name, data_type, time_ms, comparisons, swaps, is_sorted):
    """Print one row of the table"""
    print(f"{size_name:<20} {data_type:<12} {time_ms:<12.2f} "
          f"{format_number(comparisons):<15} {format_number(swaps):<15} {is_sorted}")


# ===================== TEST RUNNER =====================

def run_single_algorithm_test(algorithm_name, algorithm_func, team_member):
    """Run tests for a single algorithm and print results in table format"""
    
    # Test configurations
    sizes = [
        ("Small (100)", 100),
        ("Medium (500)", 500),
        ("Large (1,000)", 1000),
        ("Very Large (5,000)", 5000),
        ("Extra Large (10,000)", 10000)
    ]
    
    data_types = ["Random", "Sorted", "Reverse"]
    
    # Print header
    print_table_header(algorithm_name, team_member)
    
    all_results = []
    
    # Run all tests
    for size_name, size in sizes:
        for data_type in data_types:
            # Generate test data
            data = generate_data(size, data_type)
            
            # Run the algorithm
            start_time = time.perf_counter()
            sorted_data, comparisons, swaps = algorithm_func(data)
            end_time = time.perf_counter()
            
            # Calculate time in milliseconds
            time_ms = (end_time - start_time) * 1000
            
            # Verify sorting is correct
            is_sorted = sorted_data == sorted(data)
            
            # Store results
            all_results.append({
                'size_name': size_name,
                'data_type': data_type,
                'time_ms': time_ms,
                'comparisons': comparisons,
                'swaps': swaps,
                'is_sorted': is_sorted
            })
            
            # Print row immediately
            print_table_row(size_name, data_type, time_ms, comparisons, swaps, is_sorted)
    
    print("=" * 90)
    print(f"Test completed for {algorithm_name}")
    print(f"Total tests: {len(all_results)}")
    print("=" * 90)
    
    return all_results


# ===================== MAIN MENU =====================

def main():
    """Main function with menu for selecting algorithm"""
    
    # Define all algorithms
    algorithms = [
        ("Bubble Sort", bubble_sort),
        ("Insertion Sort", insertion_sort),
        ("Selection Sort", selection_sort),
        ("Quick Sort", quick_sort),
        ("Merge Sort", merge_sort),
        ("Heap Sort", heap_sort)
    ]
    
    # Team members (UPDATE THESE WITH ACTUAL NAMES)
    team_members = {
        "Bubble Sort": "BAMLAK ALEMAYEHU LEMMA - Student ID: 22700792",
        "Insertion Sort": "YOUSEF S. A. L AL ZUBAIRI - Student ID: 19701429",
        "Selection Sort": "LINA KHALID IBRAHIM ABBOUD - Student ID: 23701186",
        "Quick Sort": "NEGIN ARABZADEH - Student ID: 21009398",
        "Merge Sort": "SHAHIN ELHADI SALEM HAMMAD - Student ID: 19700367",
        "Heap Sort": "MOHAMED ALGURNO - Student ID: 22450216"
        


    }
    
    # Print project header
    print("\n" + "=" * 90)
    print("ITEC415 – PERFORMANCE ANALYSIS OF SORTING ALGORITHMS")
    print("=" * 90)
    print("\nTEAM PROJECT - SORTING ALGORITHMS PERFORMANCE ANALYSIS")
    print("Team Size: 7 Members")
    print("\nAvailable Algorithms:")
    
    # Show menu
    for i, (algo_name, _) in enumerate(algorithms, 1):
        print(f"{i}. {algo_name} - {team_members[algo_name].split(' - ')[0]}")
    
    print("\n7. Test ALL Algorithms (For Team Coordinator)")
    print("8. Exit Program")
    
    # Get user choice
    try:
        choice = int(input("\nEnter your choice (1-8): "))
        
        if 1 <= choice <= 6:
            # Test single algorithm
            algo_name, algo_func = algorithms[choice - 1]
            team_member = team_members[algo_name]
            
            print("\n" + "*" * 90)
            print(f"Starting test for {algo_name}...")
            print(f"Team Member: {team_member}")
            print("*" * 90)
            
            # Run the test
            results = run_single_algorithm_test(algo_name, algo_func, team_member)
            
            # Ask if user wants to save to file
            save = input("\nDo you want to save results to a file? (yes/no): ").lower()
            if save in ['yes', 'y']:
                filename = f"{algo_name.replace(' ', '_')}_Results.txt"
                with open(filename, 'w') as f:
                    f.write("=" * 90 + "\n")
                    f.write(f"{algo_name.upper()} TESTING RESULTS\n")
                    f.write(f"Team Member: {team_member}\n")
                    f.write("=" * 90 + "\n")
                    f.write(f"{'Test Size':<20} {'Data Type':<12} {'Time (ms)':<12} "
                           f"{'Comparisons':<15} {'Swaps':<15} {'Sorted'}\n")
                    f.write("-" * 90 + "\n")
                    
                    for result in results:
                        f.write(f"{result['size_name']:<20} {result['data_type']:<12} "
                               f"{result['time_ms']:<12.2f} "
                               f"{format_number(result['comparisons']):<15} "
                               f"{format_number(result['swaps']):<15} {result['is_sorted']}\n")
                    
                    f.write("=" * 90 + "\n")
                
                print(f"Results saved to {filename}")
        
        elif choice == 7:
            # Test ALL algorithms (for coordinator)
            print("\n" + "*" * 90)
            print("TESTING ALL ALGORITHMS")
            print("(For Team Coordinator - Complete Project Analysis)")
            print("*" * 90)
            
            for algo_name, algo_func in algorithms:
                team_member = team_members[algo_name]
                print(f"\n\nNow testing: {algo_name}")
                print(f"Team Member: {team_member}")
                print("-" * 90)
                
                # Run test for this algorithm
                run_single_algorithm_test(algo_name, algo_func, team_member)
                
                # Pause between algorithms
                if algo_name != "Heap Sort":
                    input("\nPress Enter to continue to next algorithm...")
        
        elif choice == 8:
            print("\nExiting program. Goodbye!")
            return
        
        else:
            print("Invalid choice! Please enter a number between 1 and 8.")
    
    except ValueError:
        print("Please enter a valid number!")
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {e}")


# ===================== RUN PROGRAM =====================

if __name__ == "__main__":
    # Run the program
    main()
    
    # Final message
    print("\n" + "=" * 90)
    print("Completed:")
    print("=" * 90)
    