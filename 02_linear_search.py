# # 02_linear_search.py
# """
# LINEAR SEARCH ALGORITHM
# Check each element sequentially until target is found.
# Time Complexity: O(n) - worst case checks all elements
# Real-world use: Searching unsorted data, small datasets
# """

# simple  search
# customers = ["Alice Johnson","Bob Smith", "Carol White"]
# for customer in customers:
#      if customer > customers:
#          print("there must be enought data")
# else:
#     print("this is constant search algorithm")
    
# Deeper implementations  

def linear_search(arr, target):
    """
    Find the index of target in array.
    Returns index if found, -1 if not found.
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


def linear_search_real_world():
    """Real-world example: Finding a customer by name in unsorted list"""
    
    customers = [
        {"name": "Alice Johnson", "email": "alice@email.com"},
        {"name": "Bob Smith", "email": "bob@email.com"},
        {"name": "Carol White", "email": "carol@email.com"},
        {"name": "David Brown", "email": "david@email.com"}
    ]
    
    def find_customer_by_name(customers, name):
        """Linear search through customer list"""
        for i, customer in enumerate(customers):
            if customer["name"] == name:
                return i, customer
        return -1, None
    
    print("=== LINEAR SEARCH EXAMPLE ===")
    search_name = "Carol White"
    index, customer = find_customer_by_name(customers, search_name)
    
    if index != -1:
        print(f"Found {search_name} at index {index}")
        print(f"Email: {customer['email']}")
    else:
        print(f"{search_name} not found")
    
    # Simple array example
    numbers = [10, 23, 45, 70, 11, 15]
    target = 70
    result = linear_search(numbers, target)
    print(f"\nSearching for {target} in {numbers}")
    print(f"Found at index: {result}")
    print()


if __name__ == "__main__":
    linear_search_real_world()

