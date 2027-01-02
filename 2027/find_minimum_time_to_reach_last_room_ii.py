"""
https://leetcode.com/problems/find-minimum-time-to-reach-last-room-ii/description/
"""


from heapq import heapify, heappop, heappush


class Solution:
    """
    Solution
    """

    def min_time_to_reach(self, move_time: list[list[int]]) -> int:
        """
        min time to reach
        """
        m, n = len(move_time), len(move_time[0])
        q = [(0, 0, 0, 0)]
        heapify(q)
        visited: set[tuple[int, int]] = set()

        while q:
            d, r, c, s = heappop(q)
            if r == m - 1 and c == n - 1:
                return d

            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                if nr < 0 or nr >= m or nc < 0 or nc >= n or (nr, nc) in visited:
                    continue

                visited.add((nr, nc))

                nd = (1 + (s & 1)) + max(d, move_time[nr][nc])
                heappush(q, (nd, nr, nc, s + 1))

        return -1
