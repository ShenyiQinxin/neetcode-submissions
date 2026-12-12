class Solution:
    def isValid(self, s: str) -> bool:
        close_open = {
            '}' : '{',
            ']' : '[',
            ')' : '(',

        }
        stack = []
        for c in s:
            if c in close_open.values():
                stack.append(c)
            elif stack and close_open[c] == stack[-1]:
                stack.pop()
            else:
                return False
        return not stack


        