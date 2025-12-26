# Generator Expressions Practice

Day 62 project - Learning generator expressions.

## What I Learned
- Generator expressions use `()` instead of `[]`
- More memory efficient than list comprehensions
- Can be used directly in functions like `sum()`, `max()`

## Examples
```python
# List comprehension
squares = [x**2 for x in range(10)]  # List

# Generator expression  
squares = (x**2 for x in range(10))  # Generator
```