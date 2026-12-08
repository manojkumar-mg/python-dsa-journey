
# LeetCode 1732 - Find the Highest Altitude
# Date: December 8, 2026
# Difficulty: Easy
# Approach: Running sum and maximum tracking
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# Guided approach with indentation correction

# https://leetcode.com/problems/find-the-highest-altitude/

from typing import List


class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        total = 0
        highest = 0

        for i in gain:
            total = total + i

            if total > highest:
                highest = total

        return highest


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([-5, 1, 5, 0, -7], 1),
        ([-4, -3, -2, -1, 4, 3, 2], 0),
        ([1, 2, 3], 6),
        ([-2, -3, -4], 0),
        ([3, -2, 5, -8], 6),
        ([0, 0, 0], 0)
    ]

    for gain, expected in test_cases:
        result = solution.largestAltitude(gain)

        print("Input:", gain)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
