"""
https://leetcode.com/problems/total-characters-in-string-after-transformations-ii/description/
"""


class Solution:
    """
    Solution
    """

    def length_after_transformations(self, s: str, t: int, nums: list[int]) -> int:
        """
        length after transformations
        """
        def matrix_mul(m1: list[list[int]], m2: list[list[int]]):
            res = [[0] * len(m2[0]) for _ in range(len(m1))]

            for i in range(len(m1)):
                for j in range(len(m2[0])):
                    for k in range(len(m2)):
                        res[i][j] += m1[i][k] * m2[k][j]

                    res[i][j] %= mod

            return res

        def matrix_power(m: list[list[int]], n: int):
            size = len(m)
            res = [
                [
                    1 if i == j else 0
                    for j in range(size)
                ]
                for i in range(size)
            ]
            while n > 0:
                if n & 1:
                    res = matrix_mul(res, m)
                m = matrix_mul(m, m)
                n >>= 1

            return res

        cnt = [0] * 26
        offset = ord('a')
        for i in map(ord, s):
            cnt[i - offset] += 1

        mt = [[0] * 26 for _ in range(26)]
        for i, k in enumerate(nums):
            for j in range(i + 1, i + k + 1):
                mt[i][j % 26] = 1

        mod = 10 ** 9 + 7
        final_mt = matrix_power(mt, t)
        rslt = matrix_mul([cnt], final_mt)
        return sum(rslt[0]) % mod
