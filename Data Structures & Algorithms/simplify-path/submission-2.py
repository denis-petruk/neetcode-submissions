class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        for i in path.split("/"):
            print(stack)
            if i == ".." and stack:
                stack.pop()
            elif i != "" and (i != ".." and i !="."):
                stack.append(i)
        return "/"+"/".join(stack) 
