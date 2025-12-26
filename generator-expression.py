# 1. Squares of even numbers from 1-50
evens_squared = (x**2 for x in range(1,50) if x%2 == 0)

# 2. Lengths of words in a list
words = ["hello", "world", "python", "generator"]
word_lengths = (len(word) for word in words)

# 3. Uppercase only words starting with 'p'
uppercase_p = (word.upper() for word in words if word.startswith('p'))

# 4. Read file lines and strip whitespace
lines_stripped = (line.strip() for line in open('test.txt'))

# 5. Fibonacci numbers under 100 (tricky!)
def fibo():
    a, b = 0, 1
    while a < 100:  # Stop when reaching 100
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    
    print("=== Evens Squared ===")
    index = 2
    for num in evens_squared:
        print(index , num)
        index+=2
    
    print("\n=== Word Lengths ===")
    for length in word_lengths:
        print(length)
    
    print("\n=== Uppercase starting with P")
    for word in uppercase_p:
        print(word)
    
    print("\n=== Strip whitespapece ===")
    for line in lines_stripped:
        print(line)

    print("\n=== Fibonacci ===")
    gen = fibo()
    for num in gen:
        print(num)