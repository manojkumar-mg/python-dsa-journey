# LeetCode 1512 - Number of Good Pairs
# Difficulty: Easy
# Approach: Nested loops and counting
# Performance: Solved with guidance
# Time Complexity: O(n^2)
# Space Complexity: O(1)

from typing import List

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = 0

        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] == nums[j]:
                    count += 1

        return count