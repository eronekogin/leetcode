"""
https://leetcode.com/problems/find-the-k-th-character-in-string-game-i/description/
"""


class Solution:
    """
    Solution
    """

    def kth_character(self, k: int) -> str:
        """
        kth character
        """
        return chr(ord('a') + (k - 1).bit_count())
