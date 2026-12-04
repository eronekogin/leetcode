"""
https://leetcode.com/problems/maximum-possible-number-by-binary-concatenation/description/
"""


class Solution:
    """
    Solution
    """

    def max_good_number(self, nums: list[int]) -> int:
        """
        max good number
        """
        b1 = bin(nums[0])[2:]
        b2 = bin(nums[1])[2:]
        b3 = bin(nums[2])[2:]

        return max(
            int(b1 + b2 + b3, 2),
            int(b1 + b3 + b2, 2),
            int(b2 + b1 + b3, 2),
            int(b2 + b3 + b1, 2),
            int(b3 + b1 + b2, 2),
            int(b3 + b2 + b1, 2)
        )


print(Solution().max_good_number([1, 2, 3]))
