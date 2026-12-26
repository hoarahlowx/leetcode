class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lights = [0] * 100
        for i in bulbs:
            lights[i - 1] = (lights[i - 1] + 1) % 2
        return [i + 1 for i in range(len(lights)) if lights[i] != 0]

