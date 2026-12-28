"""
https://leetcode.com/problems/total-characters-in-string-after-transformations-i/description/
"""


class Solution:
    """
    Solution
    """

    def length_after_transformations(self, s: str, t: int) -> int:
        """
        length after transformations
        """
        cnt = [0] * 26
        offset = ord('a')
        for c in map(ord, s):
            cnt[c - offset] += 1

        for _ in range(t):
            cz = cnt[-1]
            cnt[1:] = cnt[:-1]
            cnt[0] = cz
            cnt[1] += cz

        return sum(cnt) % (10 ** 9 + 7)
