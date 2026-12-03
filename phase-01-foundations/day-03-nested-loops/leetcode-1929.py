# LeetCode 1929 - Concatenation of Array
# Difficulty: Easy
# Approach: Nested loops
# Performance: Solved with guidance
# Time Complexity: O(n)
# Space Complexity: O(n)

from typing import List

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        lista = []

        for i in range(2):
            for j in nums:
                lista.append(j)

        return lista