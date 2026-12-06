
# Day 6: Python Strings
# Date: 06-12-2026

# ==========================================
# REVISION
# ==========================================

# 1. Second largest distinct element
nums = [15, 42, 8, 42, 37, 29]
x = nums[0]
y = float('-inf')

for i in nums:
    if i > x:
        x = i

for i in nums:
    if i < x and i > y:
        y = i

print("Second largest:", y)


# 2. Sum of digits of each number
nums = [123, 45, 8, 902, 56]
new = []

for i in nums:
    total = 0
    while i > 0:
        x = i % 10
        total = total + x
        i = i // 10
    new.append(total)

print("Digit sums:", new)


# ==========================================
# STRING FUNDAMENTALS
# ==========================================

# 3. String indexing and basic operations
s = "Data Science"

print("\nString Fundamentals:")
print(s[0])
print(s[4])
print(s[-1])
print(s[-3])
print(len(s))
print(s[len(s) - 2])
print("Science" in s)
print("data" in s)
print(s[0] * 3)
print(s[0] + s[-1])


# 4. String slicing
s = "PROGRAMMING"

print("\nString Slicing:")
print(s[0:4])
print(s[3:7])
print(s[:5])
print(s[7:])
print(s[-4:])
print(s[:-3])
print(s[::2])
print(s[1::2])
print(s[::-1])
print(s[8:3:-1])


# 5. String traversal
s = "PYTHON"

print("\nDirect Traversal:")
for i in s:
    print(i)

print("\nIndex-Based Traversal:")
for i in range(len(s)):
    print(i, s[i])

print("\nWhile Loop Traversal:")
i = 0
while i < len(s):
    print(s[i])
    i += 1


# ==========================================
# PRACTICE PROBLEMS
# ==========================================

# 6. Count vowels
s = "programming"
vow = ["a", "e", "i", "o", "u"]
count = 0

for x in s:
    if x in vow:
        count += 1

print("\nVowel count:", count)


# 7. Count vowels and consonants
s = "datascience"
vow = "aeiou"
count_v = 0
count_c = 0

for x in s:
    if x in vow:
        count_v += 1
    else:
        count_c += 1

print("Vowels:", count_v)
print("Consonants:", count_c)


# 8. Remove vowels
s = "datascience"
vow = "aeiou"
new = ""

for x in s:
    if x not in vow:
        new = new + x

print("Without vowels:", new)


# 9. Reverse string using while loop
s = "python"
new = ""
i = len(s) - 1

while i >= 0:
    new = new + s[i]
    i = i - 1

print("Reversed using while:", new)


# 10. Reverse string using for loop
s = "python"
new = ""

for i in range(len(s) - 1, -1, -1):
    new = new + s[i]

print("Reversed using for:", new)


# 11. Palindrome checking
s = "madam"
new = ""

for i in range(len(s) - 1, -1, -1):
    new = new + s[i]

print("Is palindrome:", new == s)


# 12. Character frequency and positions
s = "programming"
new = []
count = 0
target = "m"

for i in range(len(s)):
    if s[i] == target:
        count += 1
        new.append(i)

print("Character frequency:", count)
print("Character positions:", new)
