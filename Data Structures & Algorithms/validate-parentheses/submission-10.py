class Solution:
    def isValid(self, s: str) -> bool:
        close_open = {
            '}' : '{',
            ']' : '[',
            ')' : '('
        }
        stack = []
        for c in s:
            if c in close_open.values(): # {
                stack.append(c)
            elif not stack or close_open[c] != stack[-1]:
                return False
            else:
                stack.pop()
        return not stack
        









        