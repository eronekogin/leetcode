"""
https://leetcode.com/problems/count-the-number-of-winning-sequences/description/
"""


from collections import Counter


class Solution:
    """
    Solution
    """

    def count_winning_sequences(self, s: str) -> int:
        """
        The state is dp[i][j][v], which represents:
            The number of valid move sequences up to round i,
            where Bob's move in round i is creature j,
            and Bob's cumulative net score (Bob - Alice) is v.
        """
        mod = 10 ** 9 + 7
        n = len(s)
        si = ['FWE'.find(c) for c in s]

        dp = [[Counter() for j in range(3)] for i in range(n)]

        for i in range(n):
            for j in range(3):
                # score on the current round i.
                d = (j - si[i] + 1) % 3 - 1

                if i == 0:
                    dp[i][j][d] = 1
                else:
                    for j2 in range(3):
                        if j != j2:
                            for v in dp[i - 1][j2]:
                                dp[i][j][v + d] += dp[i - 1][j2][v]
                                dp[i][j][v + d] %= mod

        rslt = 0
        for j in range(3):
            for v in range(1, n + 1):
                rslt += dp[n - 1][j][v]

        return rslt % mod
