"""
https://leetcode.com/problems/construct-the-minimum-bitwise-array-ii/description/
"""


class Solution:
    def min_bitwise_array(self, nums: list[int]) -> list[int]:
        rslt: list[int] = []

        for x in nums:
            y = -1
            d = 1

            while x & d != 0:
                y = x - d
                d <<= 1

            rslt.append(y)

        return rslt
