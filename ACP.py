a = 5   # Binary: 0101
b = 10  # Binary: 1010

a = a ^ b  # a becomes 15 (1111)
b = a ^ b  # b becomes 5  (0101)
a = a ^ b  # a becomes 10 (1010)

print(a, b)  # Output: 10 5
