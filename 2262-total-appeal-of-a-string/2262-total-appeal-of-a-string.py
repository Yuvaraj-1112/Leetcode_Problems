class Solution:
    def appealSum(self, s: str) -> int:

        freq = defaultdict(lambda: -1)
        ans = 0
        curr = 0

        for i in range(len(s)):
            curr += i - freq[s[i]]
            ans += curr
            freq[s[i]] = i     

        return ans    