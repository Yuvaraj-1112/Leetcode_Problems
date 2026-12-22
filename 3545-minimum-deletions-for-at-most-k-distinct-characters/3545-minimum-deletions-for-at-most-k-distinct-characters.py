class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        n = len(s)
        freq = {}

        for ch in s:
           freq[ch] = freq.get(ch,0) +1

        return sum(sorted(freq.values(), reverse = True) [k:])



        