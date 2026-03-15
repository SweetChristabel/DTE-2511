

# TUPLE
result = tuple((i, i**2) for i in range(0, 11, 2))
print(f"Tuple: {result}")

# SET
words = ["apple", "apricot", "banana", "cat", "blueberry", "dog"]
result = {len(word) for word in words if word[0] in ['a', 'b']}
print(f"Set: {result}")

# DICTIONARY
words = ["apple", "cat", "banana", "dog", "elephant", "ox"]
result = {word: len(word) for word in words if len(word) > 3}
print(f"Dictionary: {result}")

