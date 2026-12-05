"""
https://leetcode.com/problems/remove-methods-from-project/description/
"""


from collections import deque


class Solution:
    """
    Solution
    """

    def remaining_methods(self, n: int, k: int, invocations: list[list[int]]) -> list[int]:
        """
        remaining methods
        """
        edges = [[] for _ in range(n)]
        indegrees = [0] * n

        for u, v in invocations:
            edges[u].append(v)
            indegrees[v] += 1

        suspicious = [False] * n
        suspicious[k] = True

        q = deque([k])
        while q:
            u = q.popleft()
            for v in edges[u]:
                indegrees[v] -= 1

                if not suspicious[v]:
                    q.append(v)
                    suspicious[v] = True

        can_remove_all = True
        for i in range(n):
            if suspicious[i] and indegrees[i] > 0:
                can_remove_all = False
                break

        if not can_remove_all:
            return list(range(n))

        return [i for i in range(n) if not suspicious[i]]
