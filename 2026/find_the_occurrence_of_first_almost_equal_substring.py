"""
https://leetcode.com/problems/find-the-occurrence-of-first-almost-equal-substring/description/
"""


class Solution:
    """
    Solution
    """

    def min_starting_index(self, s: str, pattern: str) -> int:
        """
        min starting index
        """
        def zf(s: str):
            """
            z[i] stands for the longest common prefix between s and s[i:]
            """
            n = len(s)
            z = [0] * n

            l = r = 0
            for i in range(1, n):
                if i <= r:
                    z[i] = min(r - i + 1, z[i - l])

                while i + z[i] < n and s[z[i]] == s[i + z[i]]:
                    z[i] += 1

                if i + z[i] - 1 > r:
                    l, r = i, i + z[i] - 1

            return z

        n, m = len(s), len(pattern)
        z1 = zf(pattern + s)
        z2 = zf(pattern[::-1] + s[::-1])

        for i in range(n - m + 1):
            if z1[m + i] + 1 + z2[n - i] >= m:
                # longest prefix + 1 + longest suffix
                return i

        return -1
