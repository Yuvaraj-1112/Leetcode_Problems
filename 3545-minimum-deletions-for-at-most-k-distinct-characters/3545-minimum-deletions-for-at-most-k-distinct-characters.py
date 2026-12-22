class Solution:
    def minDeletion(self, s: str, k: int) -> int:

        n = len(s)
        freq = {}

        for ch in s:
           freq[ch] = freq.get(ch,0) +1

        count = list(freq.values())

        count.sort()

        val = len(count) - k

        if not val:
            return 0

        ans = 0

        for i in range(val):
            ans += count[i]

        return ans



        