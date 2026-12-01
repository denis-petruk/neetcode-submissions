class MinStack:

    def __init__(self):
        self.min  =  float('inf')
        self.list1 = []
        self.prefix = []

    def push(self, x: int) -> None:
        self.list1.append(x)
        self.min = min(self.list1[-1], self.min)
        self.prefix.append(self.min)


    def pop(self) -> int:
        self.prefix.pop(-1)
        self.min = self.prefix[-1] if self.prefix else float('inf')
        return self.list1.pop(-1)

    def top(self) -> int:
        return self.list1[-1]

    def getMin(self) -> int:

        return self.prefix[-1]
