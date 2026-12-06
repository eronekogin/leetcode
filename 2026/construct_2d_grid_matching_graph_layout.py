"""
https://leetcode.com/problems/construct-2d-grid-matching-graph-layout/description/
"""


class Solution:
    """
    Solution
    """

    def construct_grid_layout(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        """
        construct grid layout
        """
        g = [[] for _ in range(n)]
        for u, v in edges:
            g[u].append(v)
            g[v].append(u)

        degrees = [len(row) for row in g]
        top_left = degrees.index(min(degrees))
        top_left_degree = degrees[top_left]
        first_row = [top_left]
        visited = [False] * n
        visited[top_left] = True

        r = 0
        while r < n:
            node = first_row[r]
            top_right = first_row[-1]

            if len(first_row) >= 2 and degrees[top_right] == top_left_degree:
                break

            g[node].sort(key=degrees.__getitem__)

            for next_node in g[node]:
                if not visited[next_node] and degrees[next_node] - 1 <= degrees[node]:
                    visited[next_node] = True
                    first_row.append(next_node)
                    break

            r += 1

        cols = len(first_row)
        rows = n // cols
        rslt = [[0] * cols for _ in range(rows)]
        rslt[0] = first_row

        for r in range(1, rows):
            for c in range(cols):
                for next_node in g[rslt[r - 1][c]]:
                    if not visited[next_node]:
                        rslt[r][c] = next_node
                        visited[next_node] = True
                        break

        return rslt
