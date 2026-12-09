
# LeetCode 485 - Max Consecutive Ones
# Date: December 9, 2026
# Difficulty: Easy
# Approach: Counting and maximum tracking
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# Independent logic with indentation correction

# https://leetcode.com/problems/max-consecutive-ones/

from typing import List


class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        x = 0
        y = 0

        for i in nums:
            if i == 1:
                x += 1
            else:
                x = 0

            if x > y:
                y = x

        return y


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([1, 1, 0, 1, 1, 1], 3),
        ([1, 0, 1, 1, 0, 1], 2),
        ([1, 1, 1, 1], 4),
        ([0, 0, 0], 0),
        ([1, 0, 1, 0, 1], 1),
        ([1, 1, 1, 0, 1], 3),
        ([0, 1, 1, 1, 1], 4),
        ([1], 1)
    ]

    for nums, expected in test_cases:
        result = solution.findMaxConsecutiveOnes(nums)

        print("Input:", nums)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
