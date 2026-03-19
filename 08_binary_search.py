# 08_binary_search.py
"""
BINARY SEARCH
Efficiently find element in SORTED array.
Time: O(log n) - divides search space in half each iteration
Requirements: Array must be sorted
Real-world: Phone books, dictionaries, database indexes
"""

def binary_search(arr, target):
    """
    Iterative binary search implementation.
    Returns index if found, -1 if not found.
    """
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def binary_search_recursive(arr, target, left, right):
    """Recursive implementation of binary search"""
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


def demonstrate_binary_search():
    """Show binary search with real-world example"""
    
    print("=== BINARY SEARCH ===")
    
    # Real-world: Finding a user ID in sorted database
    user_ids = [101, 205, 309, 412, 518, 623, 727, 834, 941, 1050]
    search_id = 623
    
    print(f"Sorted User IDs: {user_ids}")
    print(f"Searching for ID: {search_id}")
    
    index = binary_search(user_ids, search_id)
    print(f"Found at index: {index}")
    
    # Compare with linear search efficiency
    print(f"\nBinary search checks: ~{len(user_ids).bit_length()} comparisons")
    print(f"Linear search worst case: {len(user_ids)} comparisons")
    
    # Recursive version
    index_recursive = binary_search_recursive(user_ids, search_id, 0, len(user_ids) - 1)
    print(f"Recursive binary search result: {index_recursive}")
    print()


if __name__ == "__main__":
    demonstrate_binary_search()