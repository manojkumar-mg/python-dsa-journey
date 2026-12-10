
# LeetCode 1470 - Shuffle the Array
# Date: December 10, 2026
# Difficulty: Easy
# Approach: List indexing and append
# Time Complexity: O(n)
# Output Space Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# Independently solved without corrections

# https://leetcode.com/problems/shuffle-the-array/

from typing import List


class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        x = []

        for i in range(n):
            x.append(nums[i])
            x.append(nums[n + i])

        return x


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ([2, 5, 1, 3, 4, 7], 3, [2, 3, 5, 4, 1, 7]),
        ([1, 2, 3, 4, 4, 3, 2, 1], 4, [1, 4, 2, 3, 3, 2, 4, 1]),
        ([1, 1, 2, 2], 2, [1, 2, 1, 2]),
        ([5, 9], 1, [5, 9]),
        ([1, 2, 3, 4], 2, [1, 3, 2, 4]),
        ([7, 7, 7, 7], 2, [7, 7, 7, 7])
    ]

    for nums, n, expected in test_cases:
        result = solution.shuffle(nums, n)

        print("Input:", nums)
        print("n:", n)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
