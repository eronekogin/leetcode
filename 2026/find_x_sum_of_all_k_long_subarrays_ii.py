"""
https://leetcode.com/problems/find-x-sum-of-all-k-long-subarrays-ii/description/
"""


from collections import defaultdict

from sortedcontainers import SortedList


class Helper:
    """
    Helper
    """

    def __init__(self, x):
        self.x = x
        self.result = 0
        self.large = SortedList()
        self.small = SortedList()
        self.freqs = defaultdict(int)

    def insert(self, num):
        """
        insert
        """
        if self.freqs[num] > 0:
            self.internal_remove((self.freqs[num], num))
        self.freqs[num] += 1
        self.internal_insert((self.freqs[num], num))

    def remove(self, num):
        """
        remove
        """
        self.internal_remove((self.freqs[num], num))
        self.freqs[num] -= 1
        if self.freqs[num] > 0:
            self.internal_insert((self.freqs[num], num))

    def get(self):
        """
        get
        """
        return self.result

    def internal_insert(self, p):
        """
        internal insert
        """
        if len(self.large) < self.x or p > self.large[0]:
            self.result += p[0] * p[1]
            self.large.add(p)
            if len(self.large) > self.x:
                to_remove = self.large[0]
                self.result -= to_remove[0] * to_remove[1]
                self.large.remove(to_remove)
                self.small.add(to_remove)
        else:
            self.small.add(p)

    def internal_remove(self, p):
        """
        internal remove
        """
        if p >= self.large[0]:
            self.result -= p[0] * p[1]
            self.large.remove(p)
            if self.small:
                to_add = self.small[-1]
                self.result += to_add[0] * to_add[1]
                self.small.remove(to_add)
                self.large.add(to_add)
        else:
            self.small.remove(p)


class Solution:
    """
    Solution
    """

    def find_x_sum(self, nums, k, x):
        """
        find x sum
        """
        helper = Helper(x)
        ans = []

        for i, num in enumerate(nums):
            helper.insert(num)
            if i >= k:
                helper.remove(nums[i - k])
            if i >= k - 1:
                ans.append(helper.get())

        return ans
