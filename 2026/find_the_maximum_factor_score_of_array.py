"""
https://leetcode.com/problems/find-the-maximum-factor-score-of-array/description/
"""


from math import gcd, lcm
from typing import Counter


class Solution:
    """
    Solution
    """

    def max_score(self, nums: list[int]) -> int:
        """
        max score
        """
        def incremental(index_order):
            darr = [0] * (n + 2)
            marr = [1] * (n + 2)  # Extend length by 2
            d, m = 0, 1  # and fill marr with 1s
            for i in index_order:
                d = gcd(d, candidates[i])
                m = lcm(m, candidates[i])
                darr[i + 1], marr[i + 1] = d, m  # Offset by 1
            return darr, marr

        # Eliminate unnecessary since for any number occurred more
        # than one time, remove at most one of it does not change
        # its effect in the result
        freq, candidates = Counter(nums), []
        drest, mrest = 0, 1  # numbers from candidates
        for x in freq:  # but get gcd/lcm value
            if freq[x] > 1:  # for later merge
                drest = gcd(drest, x)
                mrest = lcm(mrest, x)
            else:
                candidates.append(x)

        # Smaller n value for
        n = len(candidates)
        dpre, mpre = incremental(range(n))  # faster processing
        dsuf, msuf = incremental(reversed(range(n)))
        # Merge both gcd/lcm values
        res = gcd(drest, dpre[-2]) * lcm(mrest, mpre[-2])
        for i in range(n):
            # Simplified check due to extended pre/suf lists
            d = gcd(drest, dpre[i], dsuf[i + 2])
            m = lcm(mrest, mpre[i], msuf[i + 2])
            res = max(res, d * m)
        return res
