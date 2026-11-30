
# Day 02 - Loops and Problem Solving
# Date: 30-11-2026

# 1. Print numbers from 1 to 5
for i in range(1, 6):
    print(i)


# 2. Sum of even numbers from 1 to 10
total = 0
for i in range(1, 11):
    if i % 2 == 0:
        total += i
print(total)


# 3. Count even numbers from 1 to 20
count = 0
for i in range(1, 21):
    if i % 2 == 0:
        count += 1
print(count)


# 4. Sum of odd numbers from 1 to 15
total = 0
for i in range(1, 16):
    if i % 2 != 0:
        total += i
print(total)


# 5. Sum of squares from 1 to 5
total = 0
for i in range(1, 6):
    total += i ** 2
print(total)


# 6. Numbers divisible by both 3 and 5
for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print(i)


# 7. While loop
i = 1
while i <= 5:
    print(i)
    i += 1


# 8. Countdown using while loop
i = 5
while i > 0:
    print(i)
    i -= 1


# 9. Break and continue
for i in range(1, 8):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)


# 10. Sum and count of multiples of 3
n = int(input("Enter a number: "))
count = 0
total = 0

for i in range(1, n + 1):
    if i % 3 == 0:
        total += i
        count += 1

print("Sum:", total)
print("Count:", count)


# 11. Factorial of a non-negative integer
n = int(input("Enter a non-negative number: "))
result = 1

for i in range(1, n + 1):
    result *= i

print("Factorial:", result)
