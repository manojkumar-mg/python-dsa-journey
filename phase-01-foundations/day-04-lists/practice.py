# Day 4 - Python Lists and Array Fundamentals
# Date: 04-12-2026

# 1. List indexing
nums = [12, 25, 38, 42, 56, 71]

print(nums[3])
print(nums[-2])
print(nums[0] + nums[4])
print(len(nums))
print(nums[len(nums) - 1])


# 2. Index-based traversal
nums = [5, 10, 15, 20]

for i in range(len(nums)):
    print(i, nums[i], i + nums[i])


# 3. Print even numbers
nums = [12, 7, 18, 9, 24, 5]

for i in nums:
    if i % 2 == 0:
        print(i)


# 4. List methods
nums = [10, 20, 30, 40]

nums.append(50)
nums.insert(2, 25)
nums.remove(20)
nums.pop()

print(nums)
print(len(nums))


# 5. Create a list of odd numbers
nums = [12, 7, 18, 9, 24, 5]
new = []

for i in nums:
    if i % 2 != 0:
        new.append(i)

print(new)


# 6. Sum of list elements
nums = [15, 8, 23, 12, 7]
total = 0

for i in nums:
    total += i

print(total)


# 7. Average of list elements
nums = [10, 25, 30, 15, 20]
total = 0
count = 0

for i in nums:
    total += i
    count += 1

average = total / count
print(average)


# 8. Find the maximum element
nums = [15, 8, 42, 12, 37, 29]
x = nums[0]

for i in nums:
    if i > x:
        x = i

print(x)


# 9. Find maximum and minimum using one loop
nums = [25, -8, 42, 12, -17, 29]
x = nums[0]
y = nums[0]

for i in nums:
    if i > x:
        x = i
    if i < y:
        y = i

print("Maximum:", x)
print("Minimum:", y)


# 10. Linear search
nums = [12, 18, 25, 35, 42, 50]
target = 35
result = -1

for i in range(len(nums)):
    if nums[i] == target:
        result = i
        break

print(result)


# 11. Count occurrences of a target
nums = [10, 20, 10, 30, 10, 40, 20]
target = 10
count = 0

for i in nums:
    if i == target:
        count += 1

print(count)


# 12. Find the second largest distinct element
nums = [-10, -5, -5, -20, -8]
x = nums[0]
y = float('-inf')

for i in nums:
    if i > x:
        x = i

for i in nums:
    if i < x and i > y:
        y = i

print(y)


# 13. Reverse a list manually
nums = [10, 20, 30, 40, 50]
new = []

for i in range(len(nums) - 1, -1, -1):
    new.append(nums[i])

print(new)