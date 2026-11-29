# Day 1 practice — Conditional logic

# Problem 1: Positive, negative, or zero
n = int(input("Enter a number: "))
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

# Problem 2: Largest of two numbers
# a, b = map(int, input().split())
# if a > b:
#     print(f"{a} is greater")
# elif a < b:
#     print(f"{b} is greater")
# else:
#     print("Both are equal")

# Problem 3: Largest of three numbers (tie-safe)
# a, b, c = map(int, input().split())
# if a >= b and a >= c:
#     print(f"{a} is largest")
# elif b >= a and b >= c:
#     print(f"{b} is largest")
# else:
#     print(f"{c} is largest")

# Problem 4: Leap year
# year = int(input())
# if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
#     print("Leap year")
# else:
#     print("Not a leap year")
