
"""
BIG O NOTATION
Describes the performance/complexity of an algorithm.
It measures how runtime or space requirements grow as input size increases.

Common Time Complexities (from fastest to slowest):
- O(1)        : Constant - same time regardless of input size
- O(log n)    : Logarithmic - divides problem in half each time
- O(n)        : Linear - time grows proportionally with input
- O(n log n)  : Linearithmic - efficient sorting algorithms
- O(n²)       : Quadratic - nested loops
- O(2^n)      : Exponential - very slow, doubles with each addition
"""

def demonstrate_big_o():
    """Examples of different time complexities"""
    
    # O(1) - Constant Time
    def get_first_element(arr):
        """Always takes same time, regardless of array size"""
        return arr[0] if arr else print("No memory in the items")

    # O(n) - Linear Time
    def find_max(arr):
        """Must check every element once"""
        max_val = arr[0]
        for num in arr:
            if num > max_val:
                max_val = num
        return max_val
    
    # O(n²) - Quadratic Time
    def find_duplicates(arr):
        """Nested loop - checks each element against every other"""
        Quadratic = []
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] == arr[j] and arr[i] not in Quadratic:
                    Quadratic.append(arr[i])
        return Quadratic
    
    # Real-world example: Database query optimization
    users = [{"id": i, "name": f"User{i}"} for i in range(1000)]
    
    # O(n) - Linear search through all users
    def find_user_linear(users, user_id):
        for user in users:
            if user["id"] == user_id:
                return user
        return None
    
    # O(1) - Using dictionary/hash map
    users_dict = {user["id"]: user for user in users}
    def find_user_constant(users_dict, user_id):
        return users_dict.get(user_id)
    
    print("=== BIG O NOTATION EXAMPLES ===")
    test_array = [3, 7, 1, 9, 2, 7, 5]
    print(f"First element (O(1)): {get_first_element(test_array)}")
    print(f"Max value (O(n)): {find_max(test_array)}")
    print(f"Quadratic (O(n²)): {find_duplicates(test_array)}")
    print()


if __name__ == "__main__":
    demonstrate_big_o()