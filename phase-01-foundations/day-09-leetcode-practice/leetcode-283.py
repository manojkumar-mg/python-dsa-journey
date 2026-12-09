
# LeetCode 283 - Move Zeroes
# Date: December 9, 2026
# Difficulty: Easy
# Approach: In-place index-based modification
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# Guided optimized solution

# https://leetcode.com/problems/move-zeroes/

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        x = 0

        for i in nums:
            if i != 0:
                nums[x] = i
                x += 1

        for i in range(x, len(nums)):
            nums[i] = 0


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 1, 2], [1, 2, 0, 0]),
        ([4, 0, 2, 0, 5], [4, 2, 5, 0, 0]),
        ([0, 0, 0], [0, 0, 0]),
        ([-1, 0, -2, 3], [-1, -2, 3, 0])
    ]

    for nums, expected in test_cases:
        print("Input:", nums)

        solution.moveZeroes(nums)

        print("Expected:", expected)
        print("Output:", nums)

        assert nums == expected
        print("PASS\n")

    print("All test cases passed!")
