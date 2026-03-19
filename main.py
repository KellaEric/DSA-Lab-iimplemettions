# main.py
"""
DATA STRUCTURES AND ALGORITHMS GUIDE
A comprehensive tutorial with real-world examples and explanations
Main file to run all demonstrations
"""

# Import all modules
import sys
import os

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import all demonstration modules
import big_o_notation
import linear_search
import linked_list
import list_methods
import tuples
import dictionaries
import sorting_algorithms
import binary_search
import quicksort
import heap_sort
import bfs
import dfs


def print_header(title):
    """Print a formatted header"""
    print("\n" + "=" * 70)
    print(f" {title}")
    print("=" * 70)


def main():
    """Run all demonstrations"""
    
    print_header("DATA STRUCTURES AND ALGORITHMS COMPREHENSIVE GUIDE")
    print()
    
    print_header("BIG O NOTATION")
    big_o_notation.demonstrate_big_o()
    
    print_header("LINEAR SEARCH")
    linear_search.linear_search_real_world()
    
    print_header("LINKED LIST")
    linked_list.linked_list_real_world()
    
    print_header("LIST METHODS")
    list_methods.demonstrate_list_methods()
    
    print_header("TUPLES")
    tuples.demonstrate_tuples()
    
    print_header("DICTIONARIES")
    dictionaries.demonstrate_dictionaries()
    
    print_header("SORTING ALGORITHMS")
    sorting_algorithms.demonstrate_sorting()
    
    print_header("BINARY SEARCH")
    binary_search.demonstrate_binary_search()
    
    print_header("QUICKSORT")
    quicksort.demonstrate_quicksort()
    
    print_header("HEAP SORT")
    heap_sort.demonstrate_heap_sort()
    
    print_header("BREADTH-FIRST SEARCH (BFS)")
    bfs.demonstrate_bfs()
    
    print_header("DEPTH-FIRST SEARCH (DFS)")
    dfs.demonstrate_dfs()
    
    print_header("SUMMARY OF TIME COMPLEXITIES")
    print("""
    Linear Search:     O(n)
    Binary Search:     O(log n) - requires sorted data
    Bubble Sort:       O(n²)
    Merge Sort:        O(n log n)
    Quicksort:         O(n log n) average
    Heap Sort:         O(n log n) guaranteed
    BFS/DFS:           O(V + E) for graphs
    
    Dictionary ops:    O(1) average
    List append:       O(1)
    List insert:       O(n)
    """)


if __name__ == "__main__":
    main()