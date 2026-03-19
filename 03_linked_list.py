# 03_linked_list.py
"""
LINKED LIST
A sequence of nodes where each node contains data and 
a reference to the next node.

Advantages:
- Dynamic size
- Easy insertion/deletion (O(1) if you have the position)

Disadvantages:
- No random access (must traverse from start)
- Extra memory for pointers
"""

class Node:
    """A single node in a linked list"""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Implementation of a singly linked list"""
    
    def __init__(self):
        self.head = None
    
    def append(self, data):
        """Add element to the end - O(n)"""
        new_node = Node(data)
        
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def prepend(self, data):
        """Add element to the beginning - O(1)"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def insert_after(self, prev_node, data):
        """Insert after a specific node - O(1)"""
        if not prev_node:
            print("Previous node cannot be None")
            return
        
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node
    
    def delete(self, key):
        """Remove first occurrence of key - O(n)"""
        current = self.head
        
        # If head needs to be deleted
        if current and current.data == key:
            self.head = current.next
            return
        
        # Search for the key
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        
        # Key not found
        if not current:
            return
        
        # Unlink the node
        prev.next = current.next
    
    def display(self):
        """Print all elements"""
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements)


def linked_list_real_world():
    """Real-world example: Browser history navigation"""
    
    print("=== LINKED LIST EXAMPLE ===")
    print("Simulating browser history:\n")
    
    # Create browser history
    history = LinkedList()
    history.append("google.com")
    history.append("github.com")
    history.append("stackoverflow.com")
    history.append("python.org")
    
    print(f"Browser History: {history.display()}")
    
    # Navigate to new site
    history.append("linkedin.com")
    print(f"After visiting LinkedIn: {history.display()}")
    
    # Delete a history entry
    history.delete("stackoverflow.com")
    print(f"After clearing stackoverflow: {history.display()}")
    print()


if __name__ == "__main__":
    linked_list_real_world()