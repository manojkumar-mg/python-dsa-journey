
# LeetCode 771 - Jewels and Stones
# Date: December 7, 2026
# Difficulty: Easy
# Approach: String traversal and membership
# Time Complexity: O(n * m)
# Auxiliary Space Complexity: O(1)
# Independent solution with indentation correction

# https://leetcode.com/problems/jewels-and-stones/


class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        count = 0

        for i in stones:
            if i in jewels:
                count += 1

        return count


if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("aA", "aAAbbbb", 3),
        ("z", "ZZ", 0),
        ("abc", "aabbccdd", 6),
        ("a", "aaaa", 4),
        ("AB", "AaBbAB", 4)
    ]

    for jewels, stones, expected in test_cases:
        result = solution.numJewelsInStones(jewels, stones)

        print("Jewels:", jewels)
        print("Stones:", stones)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
