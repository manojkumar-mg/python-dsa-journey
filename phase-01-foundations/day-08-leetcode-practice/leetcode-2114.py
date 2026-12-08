
# LeetCode 2114 - Maximum Number of Words Found in Sentences
# Date: December 8, 2026
# Difficulty: Easy
# Approach: Nested loops and maximum tracking
# Time Complexity: O(n), total characters
# Auxiliary Space Complexity: O(1)
# Guided solution

# https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/

from typing import List


class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        highest = 0

        for i in sentences:
            count = 1

            for j in i:
                if j == " ":
                    count += 1

            if count > highest:
                highest = count

        return highest


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        (["alice and bob love leetcode",
          "i think so too",
          "this is great thanks very much"], 6),

        (["please wait",
          "continue to fight",
          "continue to win"], 3),

        (["I love Python", "Hello World"], 3),

        (["Python"], 1),

        (["I am learning DSA", "Hello"], 4)
    ]

    for sentences, expected in test_cases:
        result = solution.mostWordsFound(sentences)

        print("Input:", sentences)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
