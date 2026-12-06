
# LeetCode 1108: Defanging an IP Address
# Difficulty: Easy
# Date: 06-12-2026
# Approach: String traversal and concatenation
# Time Complexity: O(n^2) worst case
# Space Complexity: O(n)
# Solved after problem explanation

# Problem:
# https://leetcode.com/problems/defanging-an-ip-address/


class Solution:
    def defangIPaddr(self, address: str) -> str:
        new = ""

        for i in address:
            if i == ".":
                new = new + "[.]"
            else:
                new = new + i

        return new


# Local test cases
if __name__ == "__main__":
    solution = Solution()

    test_cases = [
        ("1.1.1.1", "1[.]1[.]1[.]1"),
        ("255.100.50.0", "255[.]100[.]50[.]0"),
        ("0.0.0.0", "0[.]0[.]0[.]0"),
        ("192.168.1.1", "192[.]168[.]1[.]1")
    ]

    for address, expected in test_cases:
        result = solution.defangIPaddr(address)

        print("Input:", address)
        print("Expected:", expected)
        print("Output:", result)

        assert result == expected
        print("PASS\n")

    print("All test cases passed!")
