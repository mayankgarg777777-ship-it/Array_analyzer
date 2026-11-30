import numpy as np

n = int(input())
values = list(map(int, input().split()))

if len(values) != n:
    raise ValueError(f"Expected {n} integers, but got {len(values)}.")

numbers = np.array(values)

print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
print("Mean:", f"{np.mean(numbers):.2f}")
print("Elements at indices 1, 3, 5, ...:", numbers[1::2])
print("Array after adding 5:", numbers + 5)