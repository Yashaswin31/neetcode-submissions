class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        for itr in s:
            if itr in closeToOpen:
                if stack and stack[-1] == closeToOpen[itr]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(itr)
        return True if not stack else False