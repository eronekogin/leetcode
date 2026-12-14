"""
https://leetcode.com/problems/find-the-number-of-possible-ways-for-an-event/description/
"""


class Solution:
    """
    Solution
    """

    def number_of_ways(self, n: int, x: int, y: int) -> int:
        """
        number of ways
        """
        mod = 10 ** 9 + 7

        dp = [[0] * (x + 1) for _ in range(n + 1)]

        dp[0][0] = 1

        for i in range(1, n + 1):
            for j in range(1, min(x + 1, i + 1)):
                dp[i][j] = (
                    dp[i - 1][j - 1] * (x - j + 1) * y +  # open a new band
                    dp[i - 1][j] * j  # or join the existing band
                ) % mod

        return sum(dp[n]) % mod
