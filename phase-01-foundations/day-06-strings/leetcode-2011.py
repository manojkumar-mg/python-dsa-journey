
# LeetCode 2011:
# Final Value of Variable After Performing Operations
# Difficulty: Easy
# Date: 06-12-2026
# Approach: String comparison and conditional statements
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)
# Independently solved

# Problem:
# https://leetcode.com/problems/final-value-of-variable-after-performing-operations/

from typing import List


class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        x = 0

        for i in operations:
            if i == "--X":
                x = x - 1
            elif i == "X++":
                x = x + 1
            elif i == "++X":
                x = x + 1
            else:
                x = x - 1

        return x


# Local test cases
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (["--X", "X++", "X++"], 1),
        (["++X", "++X", "X++"], 3),
        (["X++", "++X", "--X", "X--"], 0),
        (["--X", "X--"], -2)
    ]

    for operations, expected in test_cases:
        result = solution.finalValueAfterOperations(operations)

        print("Input:", operations)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
