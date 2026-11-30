class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        monoStack = []
        result = [0] * len(temperatures)

        for i, temp in enumerate(temperatures):
            while monoStack and temp > temperatures[monoStack[-1]]:
                index = monoStack.pop()
                result[index] = i - index
            monoStack.append(i)

        return result