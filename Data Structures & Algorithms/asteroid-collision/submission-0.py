class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        state = []
        for ast in asteroids:
            while state and state[-1] > 0 and ast < 0:
                diff = state[-1] + ast
                if diff < 0:
                    state.pop()
                elif diff > 0:
                    break
                else:
                    state.pop()
                    break
            else:
                state.append(ast)
        return state
