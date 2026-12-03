# Day 3 - Nested Loops and Pattern Printing
# Date: 03-12-2026

# 1. Reverse an integer
n = 1234
y = 0

while n > 0:
    x = n % 10
    y = y * 10 + x
    n = n // 10

print(y)


# 2. Basic nested loops
for i in range(1, 3):
    for j in range(1, 4):
        print(i, j)


# 3. Square star pattern
n = 4

for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()


# 4. Right-angled triangle
n = 5

for i in range(n):
    for j in range(i + 1):
        print("*", end=" ")
    print()


# 5. Inverted triangle
n = 5

for i in range(n):
    for j in range(n - i):
        print("*", end=" ")
    print()


# 6. Increasing number triangle
n = 5

for i in range(n):
    for j in range(i + 1):
        print(j + 1, end=" ")
    print()


# 7. Repeated number triangle
n = 5

for i in range(n):
    for j in range(i + 1):
        print(i + 1, end=" ")
    print()


# 8. Floyd's triangle
n = 5
num = 1

for i in range(n):
    for j in range(i + 1):
        print(num, end=" ")
        num += 1
    print()


# 9. Multiplication triangle
n = 5

for i in range(n):
    for j in range(i + 1):
        print((i + 1) * (j + 1), end=" ")
    print()