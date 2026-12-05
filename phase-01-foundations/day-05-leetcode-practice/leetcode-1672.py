from typing import List


class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        y = 0

        for i in accounts:
            x = 0

            for j in i:
                x = x + j

            if x > y:
                y = x

        return y


if __name__ == "__main__":
    solution = Solution()

    print(solution.maximumWealth([[1, 2, 3], [3, 2, 1]]))
    print(solution.maximumWealth([[1, 5], [7, 3], [3, 5]]))
    print(solution.maximumWealth([[2, 8, 7], [7, 1, 3], [1, 9, 5]]))