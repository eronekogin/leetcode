"""
https://leetcode.com/problems/k-th-largest-perfect-subtree-size-in-binary-tree/description/
"""


from test_helper import TreeNode


class Solution:
    """
    Solution
    """

    def kth_largest_perfect_subtree(self, root: TreeNode, k: int) -> int:
        """
        kth largest perfect subtree
        """
        def dfs(curr_node: TreeNode | None):
            if not curr_node:
                return 0

            l = dfs(curr_node.left)
            r = dfs(curr_node.right)

            if l == r and l >= 0:
                sizes.append(l + 1)
                return l + 1

            return -1

        sizes: list[int] = []
        dfs(root)

        if len(sizes) < k:
            return -1

        sizes.sort(reverse=True)
        return (1 << sizes[k - 1]) - 1
