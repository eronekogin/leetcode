"""
https://leetcode.com/problems/find-x-sum-of-all-k-long-subarrays-i/description/
"""


class Solution:
    """
    Solution
    """

    def find_x_sum(self, nums: list[int], k: int, x: int) -> list[int]:
        """
        find x sum
        """
        def calc_sum() -> int:
            return sum(
                k * v
                for k, v in sorted(
                    freq.items(),
                    key=lambda x: (-x[1], -x[0])
                )[:x]
            )

        freq: dict[int, int] = {}
        rslt: list[int] = []

        for i, num in enumerate(nums):
            freq[num] = freq.get(num, 0) + 1

            if i < k - 1:
                continue

            if i >= k:
                prev_num = nums[i - k]
                freq[prev_num] -= 1

                if freq[prev_num] == 0:
                    del freq[prev_num]

            rslt.append(calc_sum())

        return rslt
