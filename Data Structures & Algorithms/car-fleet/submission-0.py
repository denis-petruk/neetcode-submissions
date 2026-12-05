class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = sorted(zip(position, speed),
              key=lambda car: car[0],
              reverse=True)
        for value,value2 in cars:
            if stack and (target - value) / value2 <= stack[-1]:
                continue
            stack.append((target - value) / value2)
        return len(stack)