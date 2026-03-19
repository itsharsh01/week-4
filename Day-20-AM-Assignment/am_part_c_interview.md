# Day 20 AM — Part C (Interview Ready)

## Q1 — Difference between *args and **kwargs (when to use each)

`*args`:
- Packs extra positional arguments into a tuple.
- Example: `def f(*nums): ...` where you call `f(1, 2, 3)`.
- Use when the number/order of arguments is not fixed but they are positional.

`**kwargs`:
- Packs extra keyword arguments into a dictionary.
- Example: `def g(**marks): ...` where you call `g(Alice=90, Bob=85)`.
- Use when the keys (names) matter and arguments are passed as `key=value`.

Common pattern:
- Use `*args` for “many values”.
- Use `**kwargs` for “named values”.

## Q2 (Coding) — Class `Student`

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        # Simple grading scheme (can be adjusted)
        if self.marks >= 85:
            return "A"
        if self.marks >= 70:
            return "B"
        return "C"

    def __str__(self):
        return f"Student(name={self.name}, marks={self.marks}, grade={self.calculate_grade()})"


s = Student("Anya", 88)
print(s)               # uses __str__
print(s.calculate_grade())
```

## Q3 — What are dunder methods? Why are they important? (give 3 examples)

Dunder methods are “double underscore” methods in Python that enable special/idiomatic behavior when an object is used with operators or built-in functions.

Why they matter:
- They make custom classes behave like built-in types.
- They integrate with Python syntax (operators, `print`, etc.).

Three examples:
- `__add__(self, other)`: defines `self + other` (vector addition).
- `__str__(self)`: defines the human-readable string for `print(obj)` (or `str(obj)`).
- `__repr__(self)`: defines the developer-friendly representation `repr(obj)`.

