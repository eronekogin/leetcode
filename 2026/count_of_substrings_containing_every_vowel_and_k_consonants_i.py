"""
https://leetcode.com/problems/count-of-substrings-containing-every-vowel-and-k-consonants-i/description/
"""


class Solution:
    """
    Solution
    """

    def count_of_substrings(self, word: str, k: int) -> int:
        """
        count of substrings
        """
        vowels = 'aeiou'
        vowel_cnt: dict[str, int] = {}
        consonants = 0
        cnt = 0

        l_min = l_max = 0
        for end, c in enumerate(word):
            if c in vowels:
                vowel_cnt[c] = vowel_cnt.get(c, 0) + 1
            else:
                consonants += 1

            while consonants > k and l_max < end:
                c1 = word[l_max]
                if c1 in vowels:
                    vowel_cnt[c1] -= 1
                    if vowel_cnt[c1] == 0:
                        del vowel_cnt[c1]
                else:
                    consonants -= 1

                l_max += 1
                l_min = l_max

            # Keep checking if some vowels can also be removed
            # to shrink the window to its limit
            while consonants == k and l_max < end:
                c2 = word[l_max]
                if c2 not in vowels:
                    break

                if vowel_cnt[c2] <= 1:
                    break

                vowel_cnt[c2] -= 1
                l_max += 1

            if len(vowel_cnt) == 5 and consonants == k:
                cnt += l_max - l_min + 1

        return cnt


print(Solution().count_of_substrings('iqeaouqi', 2))
