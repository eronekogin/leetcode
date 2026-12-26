"""
https://leetcode.com/problems/find-the-original-typed-string-ii/description/
"""


from functools import reduce
from itertools import accumulate

MOD = 10 ** 9 + 7


def mod_mul(a, b):
    """
    mod multiply
    """
    return (a * b) % MOD


def mod_add(a, b):
    """
    mod add
    """
    return (a + b) % MOD


def mod_sub(a, b):
    """
    mod sub
    """
    return (a - b) % MOD


class Solution:
    """
    Solution
    """

    def possible_string_count(self, word: str, k: int) -> int:
        """
        possible string count
        """
        segs = [1]
        for i in range(1, len(word)):
            if word[i] != word[i - 1]:
                segs.append(1)
            else:
                segs[-1] += 1

        total = reduce(mod_mul, segs)
        if k <= len(segs):
            return total

        dp = [1] + ([0] * (k - 1))
        for i in range(1, len(segs) + 1):
            prefix = list(accumulate(dp, mod_add, initial=0))
            dp = [0] * k
            for j in range(i, k):
                dp[j] = mod_sub(
                    prefix[j], prefix[j - min(segs[i - 1], j - i + 1)]
                )

        less_than_k = reduce(mod_add, dp)
        return mod_sub(total, less_than_k)
