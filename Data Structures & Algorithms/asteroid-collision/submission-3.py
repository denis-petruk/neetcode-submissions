class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        state = []
        i = 0
        while i < len(asteroids):
            if state and state[-1] > 0 and asteroids[i] < 0:
                diff = state[-1] + asteroids[i]
                if diff < 0:
                    state.pop()
                elif diff > 0:
                    i += 1
                else:
                    state.pop()
                    i += 1
            else:
                state.append(asteroids[i])
                i += 1
        return state
