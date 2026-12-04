# LeetCode 1480 - Running Sum of 1d Array
# Difficulty: Easy
# Approach: Running Sum
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List


class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        total = 0
        new = []

        for i in nums:
            total += i
            new.append(total)

        return new


# Test cases
if __name__ == "__main__":
    solution = Solution()

    print(solution.runningSum([1, 2, 3, 4]))
    print(solution.runningSum([1, 1, 1, 1, 1]))
    print(solution.runningSum([3, 1, 2, 10, 1]))