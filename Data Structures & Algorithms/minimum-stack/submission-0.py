class MinStack:

    def __init__(self):
        self.stack = []
        self.mini = []
        self.size = 0
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        self.size += 1
        if self.size == 1:
            self.mini.append(val)
        else:
            self.mini.append(min(val, self.mini[-1]))

    def pop(self) -> None:
        if self.size == 0:
            print("error")
        else:
            self.stack.pop()
        self.size -= 1
        self.mini.pop()

    def top(self) -> int:
        if self.size > 0:
            return self.stack[-1]
        else:
            return None

    def getMin(self) -> int:
        return self.mini[-1]