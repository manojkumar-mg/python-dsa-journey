# LeetCode 1295 - Find Numbers with Even Number of Digits
# Difficulty: Easy
# Approach: Nested Loops and Digit Counting
# Time Complexity: O(n * d)
# Space Complexity: O(1)

from typing import List


class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        count = 0

        for i in nums:
            digit = 0

            while i > 0:
                digit += 1
                i = i // 10

            if digit % 2 == 0:
                count += 1

        return count


# Test cases
if __name__ == "__main__":
    solution = Solution()

    print(solution.findNumbers([12, 345, 2, 6, 7896]))
    print(solution.findNumbers([555, 901, 482, 1771]))
    print(solution.findNumbers([1, 2, 3]))
    print(solution.findNumbers([10, 20, 30]))
    print(solution.findNumbers([100000]))