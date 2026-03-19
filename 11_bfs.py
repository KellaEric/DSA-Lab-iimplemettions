# 11_bfs.py
"""
BREADTH-FIRST SEARCH (BFS)
Explores graph level by level using a queue.
Time: O(V + E) where V=vertices, E=edges
Space: O(V)
Real-world: Shortest path, social networks, web crawling
"""

from collections import deque

def bfs(graph, start):
    """
    Breadth-First Search implementation.
    Returns list of nodes in BFS order.
    """
    visited = set()
    queue = deque([start])
    result = []
    
    while queue:
        node = queue.popleft()
        
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            # Add all unvisited neighbors to queue
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    
    return result


def bfs_shortest_path(graph, start, goal):
    """Find shortest path using BFS"""
    visited = set()
    queue = deque([(start, [start])])
    
    while queue:
        node, path = queue.popleft()
        
        if node == goal:
            return path
        
        if node not in visited:
            visited.add(node)
            
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor]))
    
    return None


def demonstrate_bfs():
    """Show BFS with social network example"""
    
    print("=== BREADTH-FIRST SEARCH (BFS) ===")
    
    # Real-world: Social network friend connections
    social_network = {
        "Alice": ["Bob", "Carol", "David"],
        "Bob": ["Alice", "Emily"],
        "Carol": ["Alice", "Frank"],
        "David": ["Alice", "George"],
        "Emily": ["Bob", "Harry"],
        "Frank": ["Carol"],
        "George": ["David"],
        "Harry": ["Emily"]
    }
    
    print("Finding connections from Alice:")
    connections = bfs(social_network, "Alice")
    print(f"BFS order: {' -> '.join(connections)}")
    
    # Find shortest path between two people
    path = bfs_shortest_path(social_network, "Alice", "Harry")
    print(f"\nShortest connection from Alice to Harry:")
    print(f"{' -> '.join(path)}")
    print(f"Degrees of separation: {len(path) - 1}")
    print()


if __name__ == "__main__":
    demonstrate_bfs()