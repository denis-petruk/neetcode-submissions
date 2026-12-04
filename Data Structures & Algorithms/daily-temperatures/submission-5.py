class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answers = [0] * len(temperatures)
        stack = []

        for index, value in enumerate(temperatures):
            while stack and value > temperatures[stack[-1]]:
                prev_index = stack.pop()
                answers[prev_index] = index - prev_index
            stack.append(index)

        return answers
