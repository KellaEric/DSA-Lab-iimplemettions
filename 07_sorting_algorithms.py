# 07_sorting_algorithms.py
"""
SORTING ALGORITHMS
Sorting: Arranging elements in a specific order.
Different algorithms have different trade-offs in time/space complexity.
"""

def bubble_sort(arr):
    """
    Bubble Sort - Simplest but inefficient
    Time: O(n²), Space: O(1)
    Real-world: Educational purposes, small datasets only
    """
    n = len(arr)
    arr = arr.copy()  # Don't modify original
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def merge_sort(arr):
    """
    Merge Sort - Efficient, stable sorting
    Time: O(n log n), Space: O(n)
    Real-world: External sorting, stable sort needed
    """
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge(left, right):
    """Helper function for merge sort"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def demonstrate_sorting():
    """Compare different sorting algorithms"""
    
    print("=== SORTING ALGORITHMS ===")
    
    # Real-world: Sorting e-commerce products by price
    products = [
        {"name": "Laptop", "price": 999},
        {"name": "Mouse", "price": 25},
        {"name": "Keyboard", "price": 75},
        {"name": "Monitor", "price": 350},
        {"name": "Webcam", "price": 80}
    ]
    
    # Using Python's built-in sort (Timsort - O(n log n))
    sorted_products = sorted(products, key=lambda x: x["price"])
    
    print("Products sorted by price:")
    for product in sorted_products:
        print(f"  {product['name']}: ${product['price']}")
    
    # Simple number sorting
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(f"\nOriginal: {numbers}")
    print(f"Bubble Sort: {bubble_sort(numbers)}")
    print(f"Merge Sort: {merge_sort(numbers)}")
    print()


if __name__ == "__main__":
    demonstrate_sorting()