# LeetCode 1342
# Number of Steps to Reduce a Number to Zero
# Difficulty: Easy
# Independent logic with minor code corrections
# Time Complexity: O(log n) for positive inputs
# Space Complexity: O(1)

class Solution:
    def numberOfSteps(self, num: int) -> int:
        count = 0

        while num > 0:
            count += 1

            if num % 2 == 0:
                num = num // 2
            else:
                num = num - 1

        return count