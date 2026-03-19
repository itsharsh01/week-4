# Day 20 AM — Part D (AI-Augmented)

## 1. Prompt used

> "Explain Python dunder methods with examples for beginners and include a custom class implementation."

## 2. AI-style output (documented)

In Python, **dunder methods** (also called *special methods*) are methods with names wrapped in double underscores, like `__init__`, `__str__`, etc. Python calls them automatically for standard operations.

Common beginner dunder methods:

- `__init__(self, ...)`: runs when you create an object (constructor).
- `__str__(self)`: defines `str(obj)` and what `print(obj)` shows.
- `__repr__(self)`: defines the “official” representation used in debugging (`repr(obj)`).
- `__add__(self, other)`: lets your objects support the `+` operator.

Example custom class: a tiny `Rectangle` that knows its area and can be added.

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height}, area={self.area()})"

    def __add__(self, other):
        # Add by combining areas (returns a new rectangle with width=1 for simplicity)
        new_area = self.area() + other.area()
        return Rectangle(new_area, 1)

    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"
```

Then:

```python
r1 = Rectangle(2, 5)
r2 = Rectangle(3, 4)
print(r1)           # uses __str__
print(repr(r1))    # uses __repr__
r3 = r1 + r2        # uses __add__
print(r3.area())
```

## 3. Evaluation

- **Are the examples correct?** Yes. The meaning and purpose of `__init__`, `__str__`, `__repr__`, and `__add__` are correctly described.
- **Is the class implementation working?** Yes. The methods are syntactically valid and follow how Python calls dunder methods for constructors, printing, and `+`.

