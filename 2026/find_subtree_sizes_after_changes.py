"""
https://leetcode.com/problems/find-subtree-sizes-after-changes/description/
"""


class Solution:
    """
    Solution
    """

    def find_subtree_sizes(self, parent: list[int], s: str) -> list[int]:
        """
        find subtree sizes
        """
        def dfs(i: int):
            c = s[i]
            above = last.get(c, -1)  # the closest ancestor with same letter
            last[c] = i

            child = first_child[i]
            while child != -1:
                dfs(child)
                child = next_sibling[child]

            last[c] = above
            if i:
                size[above if above >= 0 else parent[i]] += size[i]

        n = len(parent)
        first_child = [-1] * n
        next_sibling = [-1] * n
        size = [1] * n
        last = {}  # last[c] stands for deepest node having letter c

        for i in range(n - 1, 0, -1):
            next_sibling[i] = first_child[parent[i]]
            first_child[parent[i]] = i

        dfs(0)
        return size
