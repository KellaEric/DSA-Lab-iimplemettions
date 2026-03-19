# 06_dictionaries.py
"""
DICTIONARIES - KEY-VALUE PAIRS
Dictionaries: Hash maps that store key-value pairs.
Time Complexity: O(1) average for insert, delete, lookup
Real-world: Caches, databases, configuration, mappings
"""

def demonstrate_dictionaries():
    """Show dictionary operations with real-world examples"""
    
    print("=== DICTIONARIES (KEY-VALUE PAIRS) ===")
    
    # Real-world: User profile database
    user_database = {
        "user123": {
            "name": "Alice Johnson",
            "email": "alice@email.com",
            "age": 28,
            "premium": True
        },
        "user456": {
            "name": "Bob Smith",
            "email": "bob@email.com",
            "age": 35,
            "premium": False
        }
    }
    
    # Fast O(1) lookup
    user_id = "user123"
    user = user_database.get(user_id)
    print(f"User lookup for {user_id}: {user['name']}")
    
    # Adding new user
    user_database["user789"] = {
        "name": "Carol White",
        "email": "carol@email.com",
        "age": 42,
        "premium": True
    }
    
    # Iterating through dictionary
    print("\nPremium users:")
    for user_id, profile in user_database.items():
        if profile["premium"]:
            print(f"  - {profile['name']} ({user_id})")
    
    # Real-world: Word frequency counter
    text = "the quick brown fox jumps over the lazy dog the fox"
    word_count = {}
    
    for word in text.split():
        word_count[word] = word_count.get(word, 0) + 1
    
    print(f"\nWord frequencies: {word_count}")
    
    # Dictionary methods
    print(f"\nAll keys: {list(user_database.keys())}")
    print(f"Number of users: {len(user_database)}")
    print()


if __name__ == "__main__":
    demonstrate_dictionaries()