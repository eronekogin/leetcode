"""
https://leetcode.com/problems/find-maximum-removals-from-source-string/description/
"""


class Solution:
    """
    Solution
    """

    def max_removals(self, source: str, pattern: str, target_indices: list[int]) -> int:
        """
        dp[i][j] stands for the maximum operations can be performed from
        source[i:] and pattern[j:], then

        dp[i][j] = dp[i + 1][j] + (i in target_indices)

        which means we can skip source[i], and an operation is performed if i in 
        target_indices.

        Then if source[i] == pattern[j], dp[i][j] = max(dp[i][j], dp[i + 1][j + 1])
        """
        n, m, k = len(source), len(pattern), len(target_indices)
        can_remove = set(target_indices)

        dp = [-k] * m + [0]

        for i in range(n - 1, -1, -1):
            for j in range(m + 1):
                dp[j] += i in can_remove

                if j < m and source[i] == pattern[j]:
                    dp[j] = max(dp[j], dp[j + 1])

        return dp[0]


print(Solution().max_removals("abbaa", "aba", [0, 1, 2]))
