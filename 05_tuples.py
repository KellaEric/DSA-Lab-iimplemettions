# 05_tuples.py
"""
TUPLES - IMMUTABILITY
Tuples: Immutable sequences - cannot be changed after creation.

Use cases:
- Data that shouldn't change (coordinates, RGB colors, database records)
- Dictionary keys (must be immutable)
- Function returns with multiple values
- Slightly faster than lists
"""

def demonstrate_tuples():
    """Show tuple immutability and use cases"""
    
    print("=== TUPLES AND IMMUTABILITY ===")
    
    # Real-world: Geographic coordinates (shouldn't change)
    location = (40.7128, -74.0060)  # New York City
    latitude, longitude = location  # Tuple unpacking
    print(f"NYC Coordinates: Lat={latitude}, Lon={longitude}")
    
    # Real-world: RGB color values
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    print(f"Primary colors: Red={RED}, Green={GREEN}, Blue={BLUE}")
    
    # Tuples as dictionary keys (lists can't be keys)
    chess_board = {
        (0, 0): "Rook",
        (0, 1): "Knight",
        (0, 2): "Bishop"
    }
    print(f"\nChess piece at (0,1): {chess_board[(0, 1)]}")
    
    # Attempting to modify raises error
    try:
        location[0] = 50.0  # This will fail
    except TypeError as e:
        print(f"\nCannot modify tuple: {e}")
    
    # But you can create a new tuple
    new_location = (50.0, location[1])
    print(f"New location (different object): {new_location}")
    print()


if __name__ == "__main__":
    demonstrate_tuples()