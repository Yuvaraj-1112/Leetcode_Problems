class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        m = len(word1)
        n = len(word2)
        res = ''

        i,j = 0,0

        while i < m or j < n:
            if i <= j and i < m:
                res += word1[i]
                i += 1

            elif j < i and j < n:
                res += word2[j]
                j += 1

            elif j < n and i == m:
                res += word2[j]
                j += 1

            elif i < m and j == n:
                res += word1[i]
                i += 1

        return res
        