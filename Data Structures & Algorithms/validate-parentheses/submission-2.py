class Solution:
    def isValid(self, s: str) -> bool:
        dic = {
            '(': ')',
            '[': ']',
            '{': '}',
        }
        stack = [] 

        for c in s:
            if stack and c not in dic:
                top_stack = stack.pop()
                if dic[top_stack] != c:
                    return False
            elif c not in dic:
                return False
            else:
                stack.append(c)
        return len(stack) == 0
        