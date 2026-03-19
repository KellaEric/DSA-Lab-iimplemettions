# 12_dfs.py
"""
DEPTH-FIRST SEARCH (DFS)
Explores graph by going as deep as possible before backtracking.
Time: O(V + E)
Space: O(V)
Real-world: Maze solving, topological sorting, cycle detection
"""

def dfs_recursive(graph, node, visited=None):
    """
    Recursive DFS implementation.
    Returns list of nodes in DFS order.
    """
    if visited is None:
        visited = set()
    
    visited.add(node)
    result = [node]
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            result.extend(dfs_recursive(graph, neighbor, visited))
    
    return result


def dfs_iterative(graph, start):
    """
    Iterative DFS using stack.
    """
    visited = set()
    stack = [start]
    result = []
    
    while stack:
        node = stack.pop()
        
        if node not in visited:
            visited.add(node)
            result.append(node)
            
            # Add neighbors to stack (reverse order for same result as recursive)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return result


def find_all_paths(graph, start, goal, path=None):
    """Find all paths between two nodes using DFS"""
    if path is None:
        path = []
    
    path = path + [start]
    
    if start == goal:
        return [path]
    
    paths = []
    for neighbor in graph[start]:
        if neighbor not in path:  # Avoid cycles
            new_paths = find_all_paths(graph, neighbor, goal, path)
            paths.extend(new_paths)
    
    return paths


def demonstrate_dfs():
    """Show DFS with file system traversal example"""
    
    print("=== DEPTH-FIRST SEARCH (DFS) ===")
    
    # Real-world: File system directory structure
    file_system = {
        "root": ["home", "etc", "var"],
        "home": ["user1", "user2"],
        "user1": ["documents", "downloads"],
        "documents": ["work", "personal"],
        "work": [],
        "personal": [],
        "downloads": [],
        "user2": ["photos"],
        "photos": [],
        "etc": ["config"],
        "config": [],
        "var": ["log"],
        "log": []
    }
    
    print("File system traversal from root (DFS):")
    traversal = dfs_recursive(file_system, "root")
    print(f"Recursive DFS: {' -> '.join(traversal)}")
    
    traversal_iter = dfs_iterative(file_system, "root")
    print(f"Iterative DFS: {' -> '.join(traversal_iter)}")
    
    # Find all paths
    all_paths = find_all_paths(file_system, "root", "work")
    print(f"\nAll paths from root to work folder:")
    for i, path in enumerate(all_paths, 1):
        print(f"  Path {i}: {' -> '.join(path)}")
    print()


if __name__ == "__main__":
    demonstrate_dfs()