# 09_quicksort.py
"""
QUICKSORT
Divide and conquer sorting algorithm.
Time: O(n log n) average, O(n²) worst case
Space: O(log n)
Real-world: General-purpose sorting, in-memory datasets
"""

def quicksort(arr):
    """
    Quicksort implementation using last element as pivot.
    """
    if len(arr) <= 1:
        return arr
    
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    
    return quicksort(left) + [pivot] + quicksort(right)


def quicksort_inplace(arr, low, high):
    """In-place quicksort (more memory efficient)"""
    if low < high:
        pi = partition(arr, low, high)
        quicksort_inplace(arr, low, pi - 1)
        quicksort_inplace(arr, pi + 1, high)


def partition(arr, low, high):
    """Partition helper for in-place quicksort"""
    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def demonstrate_quicksort():
    """Show quicksort with real-world example"""
    
    print("=== QUICKSORT ===")
    
    # Real-world: Sorting exam scores
    exam_scores = [78, 92, 45, 88, 67, 95, 73, 81, 59, 90]
    print(f"Unsorted scores: {exam_scores}")
    
    sorted_scores = quicksort(exam_scores)
    print(f"Sorted scores: {sorted_scores}")
    
    # Calculate grade distribution
    grades = {
        'A': [s for s in sorted_scores if s >= 90],
        'B': [s for s in sorted_scores if 80 <= s < 90],
        'C': [s for s in sorted_scores if 70 <= s < 80],
        'D': [s for s in sorted_scores if 60 <= s < 70],
        'F': [s for s in sorted_scores if s < 60]
    }
    
    print("\nGrade distribution:")
    for grade, scores in grades.items():
        if scores:
            print(f"  {grade}: {len(scores)} students - {scores}")
    print()


if __name__ == "__main__":
    demonstrate_quicksort()