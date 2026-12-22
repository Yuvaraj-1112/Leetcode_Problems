from collections import defaultdict

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = defaultdict(int)

        for ch in s:
           freq[ch] += 1

        return sum(sorted(freq.values(), reverse = True) [k:])



        