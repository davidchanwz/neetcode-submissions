class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False
        pairs = {
            '(': ')',
            '{': '}',
            '[': ']'
        }
        stack = []
        for c in s:
            if c in pairs:
                stack.append(c)
            elif not stack or c != pairs.get(stack.pop()):
                return False
        return not stack


            