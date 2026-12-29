class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if stack and t == '+':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a + b)
            elif stack and t == '-':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a - b)
            elif stack and t == '*':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a * b)
            elif stack and t == '/':
                b = int(stack.pop())
                a = int(stack.pop())
                stack.append(a / b)
            else:
                stack.append(t)
        return int(stack[-1])