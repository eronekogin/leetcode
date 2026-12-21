"""
https://leetcode.com/problems/minimum-division-operations-to-make-array-non-decreasing/description/
"""

from math import isqrt


class Solution:
    """
    Solution
    """

    def min_operations(self, nums: list[int]) -> int:
        """
        min operations
        """
        def find_num(x: int):
            if x % 2 == 0:
                return 2

            for i in range(3, isqrt(x) + 1, 2):
                if x % i == 0:
                    return i

            return x

        rslt = 0
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                continue

            nums[i] = find_num(nums[i])
            if nums[i] > nums[i + 1]:
                return -1

            rslt += 1

        return rslt
