class Solution:
    def isValid(self, s: str) -> bool:
        dic = {
            '(': ')',
            '[': ']',
            '{': '}',
        }
        stack = [] 

        for c in s:
            if c not in dic:
                if not stack:
                    return False
                top_stack = stack.pop()
                if dic[top_stack] != c:
                    return False
            else:
                stack.append(c)
        return len(stack) == 0
        