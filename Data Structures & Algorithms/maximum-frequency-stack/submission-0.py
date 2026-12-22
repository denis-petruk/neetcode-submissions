class FreqStack:

    def __init__(self):
        self.stack = []
        self.freq = {}

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.freq[val] = self.freq.get(val, 0) + 1

    def pop(self) -> int:
        max_freq = max(self.freq.values())
        holder = []
        
        while self.stack and self.freq[self.stack[-1]] != max_freq:
            holder.append(self.stack.pop())
            
        val = self.stack.pop()
        self.freq[val] -= 1
        
        while holder:
            self.stack.append(holder.pop())
            
        return val
