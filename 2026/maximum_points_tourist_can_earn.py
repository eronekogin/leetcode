"""
https://leetcode.com/problems/maximum-points-tourist-can-earn/description/
"""


class Solution:
    """
    Solution
    """

    def max_score(
        self,
        n: int,
        k: int,
        stay_score: list[list[int]],
        travel_score: list[list[int]]
    ) -> int:
        """
        max score
        """
        curr = [0] * n
        prev = [0] * n

        for day in range(k - 1, -1, -1):
            for city in range(n):
                move = max(p + s for p, s in zip(prev, travel_score[city]))
                stay = max(curr[city], prev[city] + stay_score[day][city])

                curr[city] = max(move, stay)

            prev, curr = curr, prev

        return max(prev)
