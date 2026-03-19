# 10_heap_sort.py
"""
HEAP SORT
Uses binary heap data structure.
Time: O(n log n) guaranteed
Space: O(1)
Real-world: Priority queues, when consistent O(n log n) needed
"""

import heapq

def heapify(arr, n, i):
    """Convert subtree rooted at index i into a max heap"""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    
    if right < n and arr[right] > arr[largest]:
        largest = right
    
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    """Heap sort implementation"""
    arr = arr.copy()
    n = len(arr)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    
    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    
    return arr


def demonstrate_heap_sort():
    """Show heap sort with priority queue example"""
    
    print("=== HEAP SORT ===")
    
    # Real-world: Task priority system
    tasks = []
    
    # Add tasks with priorities (lower number = higher priority)
    heapq.heappush(tasks, (1, "Critical bug fix"))
    heapq.heappush(tasks, (3, "Write documentation"))
    heapq.heappush(tasks, (2, "Code review"))
    heapq.heappush(tasks, (1, "Security patch"))
    heapq.heappush(tasks, (4, "Refactor code"))
    
    print("Tasks processed by priority:")
    while tasks:
        priority, task = heapq.heappop(tasks)
        print(f"  Priority {priority}: {task}")
    
    # Regular heap sort on numbers
    numbers = [12, 11, 13, 5, 6, 7]
    print(f"\nOriginal: {numbers}")
    print(f"Heap sorted: {heap_sort(numbers)}")
    print()


if __name__ == "__main__":
    demonstrate_heap_sort()