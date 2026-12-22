"""
https://leetcode.com/problems/check-if-dfs-strings-are-palindromes/description/
"""


class Solution:
    """
    Solution
    """

    def find_answer(self, parent: list[int], s: str) -> list[bool]:
        """
        find answer
        """
        def hash_fn(c: str):
            return (ord(c) * 127) % mod

        def hash_from_hashes(lens: list[int], hashes: list[int]):
            h = hashes[0]
            for i in range(1, len(hashes)):
                h = (h * powers[lens[i]] + hashes[i]) % mod

            return h

        def dfs(x: int):
            h = hash_fn(s[x])

            if not children[x]:
                return (1, h, h)

            lens: list[int] = []
            hashes: list[int] = []
            rhashes: list[int] = []
            for l, hs, rhs in [dfs(y) for y in children[x]] + [(1, h, h)]:
                lens.append(l)
                hashes.append(hs)
                rhashes.append(rhs)

            hs = hash_from_hashes(lens, hashes)
            rhs = hash_from_hashes(lens[::-1], rhashes[::-1])

            rslt[x] = hs == rhs

            return (sum(lens), hs, rhs)

        mod = 10 ** 9 + 7
        n = len(parent)
        children = [[] for _ in range(n)]

        for child, p in enumerate(parent):
            if p != -1:
                children[p].append(child)

        powers = [1] * n
        for i in range(1, n):
            powers[i] = (powers[i - 1] * 127) % mod

        rslt = [True] * n
        dfs(0)
        return rslt
