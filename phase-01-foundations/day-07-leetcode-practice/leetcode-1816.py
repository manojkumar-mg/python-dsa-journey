
# LeetCode 1816 - Truncate Sentence
# Date: December 7, 2026
# Difficulty: Easy
# Approach: Character traversal and space counting
# Time Complexity: O(n^2) worst case
# Space Complexity: O(n)
# Guided approach with indentation correction

# https://leetcode.com/problems/truncate-sentence/


class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        count = 0
        new = ""

        for i in s:
            if i == " ":
                count += 1
                if count == k:
                    break

            new = new + i

        return new


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("Hello how are you Contestant", 4, "Hello how are you"),
        ("What is the solution to this problem", 4, "What is the solution"),
        ("I love Python", 2, "I love"),
        ("Hello World", 1, "Hello"),
        ("Data Science", 2, "Data Science"),
        ("Python", 1, "Python")
    ]

    for s, k, expected in test_cases:
        result = solution.truncateSentence(s, k)

        print("Sentence:", s)
        print("k:", k)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
