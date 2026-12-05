from typing import List


class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        new = []

        for i in nums:
            x = 0

            for j in nums:
                if i > j:
                    x += 1

            new.append(x)

        return new


if __name__ == "__main__":
    solution = Solution()

    print(solution.smallerNumbersThanCurrent([8, 1, 2, 2, 3]))
    print(solution.smallerNumbersThanCurrent([6, 5, 4, 8]))
    print(solution.smallerNumbersThanCurrent([7, 7, 7, 7]))