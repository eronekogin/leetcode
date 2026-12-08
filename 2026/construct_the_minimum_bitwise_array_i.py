"""
https://leetcode.com/problems/construct-the-minimum-bitwise-array-i/description/
"""


class Solution:
    """
    Solution
    """

    def min_bitwise_array(self, nums: list[int]) -> list[int]:
        """
        a | (a + 1) sets the rigtmost zero bit of a to one.

        So subtracting any existing 1 bit from elements from nums
        could eventually allow us to get the minimized a without
        changing the bit number on other bits.
        """
        rslt: list[int] = []

        for x in nums:
            y = -1
            d = 1

            while x & d != 0:
                y = x - d
                d <<= 1

            rslt.append(y)

        return rslt
