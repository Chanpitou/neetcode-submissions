class MinStack:

    def __init__(self):
        self.stack = []
        self.val_min = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        temp_val = min(val, self.val_min[-1] if self.val_min else val)
        self.val_min.append(temp_val)

    def pop(self) -> None:
        self.stack.pop()
        self.val_min.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.val_min[-1]
