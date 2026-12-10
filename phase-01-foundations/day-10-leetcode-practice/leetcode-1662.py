
# LeetCode 1662 - Check If Two String Arrays are Equivalent
# Date: December 10, 2026
# Difficulty: Easy
# Approach: String concatenation and comparison
# Time Complexity: O(N^2 + M^2) worst case
# Auxiliary Space Complexity: O(N + M)
# N and M are total character counts
# Guided approach, correctly implemented without corrections

# https://leetcode.com/problems/check-if-two-string-arrays-are-equivalent/

from typing import List


class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        x = ""
        y = ""

        for i in word1:
            x = x + i

        for j in word2:
            y = y + j

        return x == y


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (["ab", "c"], ["a", "bc"], True),
        (["a", "cb"], ["ab", "c"], False),
        (["abc", "d", "defg"], ["abcddefg"], True),
        (["hello", "world"], ["helloworld"], True),
        (["abc"], ["ABC"], False),
        (["a", "b"], ["abc"], False),
        (["a", "b", "c"], ["abc"], True),
        (["python"], ["python"], True)
    ]

    for word1, word2, expected in test_cases:
        result = solution.arrayStringsAreEqual(word1, word2)

        print("Word1:", word1)
        print("Word2:", word2)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
