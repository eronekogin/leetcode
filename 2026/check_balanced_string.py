"""
https://leetcode.com/problems/check-balanced-string/description/
"""


class Solution:
    """
    Solution
    """

    def is_balanced(self, num: str) -> bool:
        """
        is balanced
        """
        odd_sum = 0
        total = 0

        for i, x in enumerate(map(int, num)):
            if i & 1:
                odd_sum += x

            total += x

        return total == (odd_sum << 1)
