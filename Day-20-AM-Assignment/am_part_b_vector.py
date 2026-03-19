"""
Day 20 AM — Part B (Stretch): Vector class

Implement dunder methods:
 - __add__  -> vector addition
 - __sub__  -> vector subtraction
 - __mul__  -> scalar multiplication
 - __repr__ -> readable output
"""

from __future__ import annotations


class Vector:
    def __init__(self, values):
        if not isinstance(values, tuple):
            raise TypeError("Vector must be initialized with a tuple of numbers")
        # Keep an immutable representation internally.
        self.values = values

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must have the same length for addition")

        out = []
        for i in range(len(self.values)):
            out.append(self.values[i] + other.values[i])
        return Vector(tuple(out))

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        if len(self.values) != len(other.values):
            raise ValueError("Vectors must have the same length for subtraction")

        out = []
        for i in range(len(self.values)):
            out.append(self.values[i] - other.values[i])
        return Vector(tuple(out))

    def __mul__(self, scalar):
        # Scalar multiplication: Vector * scalar
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        out = []
        for x in self.values:
            out.append(x * scalar)
        return Vector(tuple(out))

    def __repr__(self):
        return f"Vector({', '.join(str(x) for x in self.values)})"


def _demo():
    v1 = Vector((1, 2, 3))
    v2 = Vector((4, 5, 6))

    print("v1:", v1)
    print("v2:", v2)
    print("v1 + v2:", v1 + v2)
    print("v1 - v2:", v1 - v2)
    print("v1 * 10:", v1 * 10)


if __name__ == "__main__":
    _demo()

