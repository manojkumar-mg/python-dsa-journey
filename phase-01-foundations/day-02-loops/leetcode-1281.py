# LeetCode 1281
# Subtract the Product and Sum of Digits of an Integer
# Difficulty: Easy
# Solved with guidance
# Time Complexity: O(log n)
# Space Complexity: O(1)

class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        total = 0
        prod = 1

        while n > 0:
            x = n % 10
            total += x
            prod *= x
            n = n // 10

        return prod - total