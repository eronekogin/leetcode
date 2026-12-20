"""
https://leetcode.com/problems/count-substrings-with-k-frequency-characters-i/description/
"""


from string import ascii_lowercase


class Solution:
    """
    Solutions
    """

    def number_of_substrings(self, s: str, k: int) -> int:
        """
        number of substrings
        """
        n = len(s)
        rslt = n * (n + 1) // 2
        if k == 1:
            return rslt

        cnt = {c: 0 for c in ascii_lowercase}

        start = 0
        for end, c in enumerate(s):
            cnt[c] += 1

            # keep cnt for all chars less than k
            while cnt[c] >= k:
                cnt[s[start]] -= 1
                start += 1

            # total number of substrings ending at end
            # from start would have its chars occurrence less
            # than k
            rslt -= end - start + 1

        return rslt


print(Solution().number_of_substrings('abcde', 1))
