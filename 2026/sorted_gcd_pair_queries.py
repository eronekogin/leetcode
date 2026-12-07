"""
https://leetcode.com/problems/sorted-gcd-pair-queries/description/
"""


from bisect import bisect_left


class Solution:
    """
    Solution
    """

    def gcd_values(self, nums: list[int], queries: list[int]) -> list[int]:
        """
        gcd values
        """
        m = max(nums)
        cnt = [0] * (m + 1)

        # Calculate occurences of each possible number in nums
        for x in nums:
            cnt[x] += 1

        # Calculate the total number of elements that are multiples
        # of i
        for i in range(1, m + 1):
            for j in range(i * 2, m + 1, i):
                cnt[i] += cnt[j]

        # Calculate all pairs whose gcd is a multiple of i
        for i in range(1, m + 1):
            cnt[i] = cnt[i] * (cnt[i] - 1) // 2

        # Calculate all paris whose gcd is exactly i
        for i in range(m, 0, -1):
            for j in range(i * 2, m + 1, i):
                cnt[i] -= cnt[j]

        # Calculate prefix sums
        for i in range(1, m + 1):
            cnt[i] += cnt[i - 1]

        # now q + 1 stands for the previous existing gcds, so we
        # bisect left search it in the final cnt to get the index i
        # cnt[i]'s gcd is >= i
        return [
            bisect_left(cnt, q + 1)
            for q in queries
        ]
