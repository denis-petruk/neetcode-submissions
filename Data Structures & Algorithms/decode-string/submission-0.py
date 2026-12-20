import string

class Solution:
    def decodeString(self, s: str) -> str:
        if "["not in s and "]" not in s:
            return s
        stack = list()
        numbers = ["0","1","2","3","4","5","6","7","8","9"]
        for index, value in enumerate(s):
            if s[index] != "]":
                stack.append(s[index])
            else:
                substr = ""
                while stack and stack[-1] != "[":
                    substr = stack.pop() + substr
                stack.pop()
                multi = ""
                while stack and stack[-1] in numbers:
                    multi = stack.pop() + multi
                stack.append(int(multi) * substr)

        return "".join(stack)
                    
                