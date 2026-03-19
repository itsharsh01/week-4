"""
Day 20 AM — Part A

Concept application using only loops (no built-in max/min/sum), plus
dictionary, tuples, *args and **kwargs.
"""


def max_in_list(nums):
    """Return maximum element using loops only (no built-in max())."""
    if not nums:
        raise ValueError("empty list")
    best = nums[0]
    for x in nums[1:]:
        if x > best:
            best = x
    return best


def min_in_list(nums):
    """Return minimum element using loops only (no built-in min())."""
    if not nums:
        raise ValueError("empty list")
    best = nums[0]
    for x in nums[1:]:
        if x < best:
            best = x
    return best


def frequency_count(nums):
    """Count frequency of each element using a dictionary."""
    freq = {}
    for x in nums:
        if x in freq:
            freq[x] += 1
        else:
            freq[x] = 1
    return freq


def reverse_number(n):
    """Reverse a number using only a while loop (no string conversion)."""
    sign = -1 if n < 0 else 1
    n = abs(n)

    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    return sign * rev


def is_palindrome_number(n):
    """Return True if n is a palindrome (no string conversion)."""
    if n < 0:
        return False

    original = n
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n //= 10
    return original == rev


def tuples_list_to_dict(pairs):
    """Convert list of tuples [(key, value)] into a dictionary using loops."""
    out = {}
    for key, value in pairs:
        out[key] = value
    return out


def key_with_highest_value(d):
    """Find the key with the highest value using loops only."""
    if not d:
        raise ValueError("empty dictionary")

    best_key = None
    best_val = None
    for k, v in d.items():
        if best_val is None or v > best_val:
            best_key = k
            best_val = v
    return best_key


def sum_and_average(*nums):
    """Accept multiple numbers and return (sum, average) without sum()."""
    if len(nums) == 0:
        raise ValueError("provide at least one number")

    total = 0
    for x in nums:
        total += x
    avg = total / len(nums)
    return total, float(avg)


def student_with_highest_marks(**student_marks):
    """Return the student name with the highest marks from kwargs."""
    if not student_marks:
        raise ValueError("provide at least one student")

    best_name = None
    best_marks = None
    for name, marks in student_marks.items():
        if best_marks is None or marks > best_marks:
            best_name = name
            best_marks = marks
    return best_name


def _demo():
    nums = [5, 2, 9, 2, 7]
    print("max:", max_in_list(nums))
    print("min:", min_in_list(nums))
    print("freq:", frequency_count(nums))

    n = 12321
    print("reverse(1234):", reverse_number(1234))
    print("is_palindrome(12321):", is_palindrome_number(n))

    pairs = [("a", 1), ("b", 2)]
    print("tuples->dict:", tuples_list_to_dict(pairs))
    print("key with highest value:", key_with_highest_value({"x": 3, "y": 10}))

    total, avg = sum_and_average(1, 2, 3, 4)
    print("sum_and_average:", total, avg)

    top = student_with_highest_marks(Anya=88, Ben=72, Chloe=91)
    print("highest marks student:", top)


if __name__ == "__main__":
    _demo()
