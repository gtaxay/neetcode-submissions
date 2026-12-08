class Solution:
    def isValid(self, s: str) -> bool:

        # stack
        # matching elements
        # pop and make sure if see closed

        chars = {')': '(', ']': '[', '}':'{'}
        stack = []

        for c in s:
            if c in chars:
                if not stack or stack.pop() != chars[c]:
                    return False
            else:
                stack.append(c)
        
        # make sure stack is empty
        return len(stack) == 0
        