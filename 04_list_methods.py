# 04_list_methods.py
"""
PYTHON LIST METHODS
Python Lists are dynamic arrays with built-in methods.
They provide O(1) access by index and O(1) append at end.
"""

def demonstrate_list_methods():
    """Show common list operations with real-world context"""
    
    print("=== PYTHON LIST METHODS ===")
    
    # Real-world: Managing a todo list
    todo_list = ["Write report", "Send emails"]
    print(f"Initial todos: {todo_list}")
    
    # append() - Add single item to end - O(1)
    todo_list.append("Call client")
    print(f"After append: {todo_list}")
    
    # extend() - Add multiple items - O(k) where k is items added
    todo_list.extend(["Review code", "Update documentation"])
    print(f"After extend: {todo_list}")
    
    # insert() - Add at specific position - O(n)
    todo_list.insert(1, "URGENT: Fix bug")
    print(f"After insert at index 1: {todo_list}")
    
    # remove() - Remove first occurrence - O(n)
    todo_list.remove("Send emails")
    print(f"After removing 'Send emails': {todo_list}")
    
    # Other useful methods
    print(f"\nList length: {len(todo_list)}")
    print(f"Index of 'Call client': {todo_list.index('Call client')}")
    print(f"Count of 'Review code': {todo_list.count('Review code')}")
    
    # pop() - Remove and return item
    completed = todo_list.pop(0)
    print(f"\nCompleted task: {completed}")
    print(f"Remaining todos: {todo_list}")
    print()


if __name__ == "__main__":
    demonstrate_list_methods()