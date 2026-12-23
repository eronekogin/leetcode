"""
https://leetcode.com/problems/find-the-original-typed-string-i/description/
"""


class Solution:
    """
    Solution
    """

    def possible_string_count(self, word: str) -> int:
        """
        possible string count
        """
        cnt = 0
        i, n = 0, len(word)

        while i < n:
            j = i + 1
            while j < n and word[j] == word[i]:
                j += 1

            # bbbb can produce b, bb, bbb, bbbb
            # but for the full text, it should only
            # be counted once in the last result
            cnt += j - i - 1

            i = j

        return cnt + 1


print(Solution().possible_string_count('abbcccc'))
