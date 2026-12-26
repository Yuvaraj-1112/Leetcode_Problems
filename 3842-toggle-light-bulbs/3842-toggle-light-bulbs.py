class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        freq = Counter(bulbs)
        res = []

        for key,value in freq.items():
            if value % 2 != 0:
                res.append(key)

        return sorted(res)
        