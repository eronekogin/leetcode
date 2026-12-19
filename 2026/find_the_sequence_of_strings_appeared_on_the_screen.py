"""
https://leetcode.com/problems/find-the-sequence-of-strings-appeared-on-the-screen/description/
"""

from string import ascii_lowercase


class Solution:
    """
    Solution
    """

    def string_sequence(self, target: str) -> list[str]:
        """
        string sequence
        """
        rslt: list[str] = []
        chars: list[str] = []
        memo = {c: i for i, c in enumerate(ascii_lowercase)}

        for c in target:
            chars.append('a')
            rslt.append(''.join(chars))

            while chars[-1] != c:
                chars[-1] = ascii_lowercase[(memo[chars[-1]] + 1) % 26]
                rslt.append(''.join(chars))

        return rslt
