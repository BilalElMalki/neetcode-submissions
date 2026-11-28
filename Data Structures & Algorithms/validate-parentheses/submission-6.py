class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        brackets = {')' : '(',
                    '}' : '{',
                    ']' : '['}
        
        if(len(s) % 2 != 0):
            return False
        else:
            for char in s:
                if char in brackets:
                    if not stack or stack[-1] != brackets[char]:
                        return False
                    stack.pop()
                else:
                    stack.append(char)
            return not stack