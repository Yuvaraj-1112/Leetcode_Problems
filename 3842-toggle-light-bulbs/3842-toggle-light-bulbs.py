class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        toggle = set()

        for bulb in bulbs:
            if bulb in toggle:
                toggle.remove(bulb)

            else:
                toggle.add(bulb)

        return sorted(toggle)
        