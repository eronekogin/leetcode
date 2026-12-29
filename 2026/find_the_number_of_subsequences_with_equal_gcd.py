"""
https://leetcode.com/problems/find-the-number-of-subsequences-with-equal-gcd/description/
"""


from math import gcd


class Solution:
    """
    Solution
    """

    def subsequence_pair_count(self, nums: list[int]) -> int:
        """
        subsequence pair count
        """
        mod = 10 ** 9 + 7
        mg = max(nums)  # max possible gcd
        dp = [[0] * (mg + 1) for _ in range(mg + 1)]
        dp[0][0] = 1

        for x in nums:
            ndp = [[0] * (mg + 1) for _ in range(mg + 1)]

            for j in range(mg + 1):
                g1 = gcd(j, x)

                for k in range(mg + 1):
                    v = dp[j][k]
                    if v == 0:
                        continue

                    g2 = gcd(k, x)

                    # Not add x to any sequence
                    ndp[j][k] = (ndp[j][k] + v) % mod

                    # add x to seq1
                    ndp[g1][k] = (ndp[g1][k] + v) % mod

                    # add x to seq2
                    ndp[j][g2] = (ndp[j][g2] + v) % mod

            dp = ndp

        rslt = 0
        for g in range(1, mg + 1):
            rslt = (rslt + dp[g][g]) % mod

        return rslt
