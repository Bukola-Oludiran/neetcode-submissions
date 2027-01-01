class MyStack:

    def __init__(self):
        self.first = []
        self.second = []
        

    def push(self, x: int) -> None:
        self.first.append(x)
    def pop(self) -> int:
        if (len(self.first) > 0):
            while (len(self.first) > 1):        
                self.second.append(self.first.pop(0))
            return (self.first.pop())
        else:
            while (len(self.second) > 1):        
                self.first.append(self.second.pop(0))
            return (self.second.pop())

    def top(self) -> int:
        if (len(self.first) > 0):
            while (len(self.first) > 1):        
                self.second.append(self.first.pop(0))
            value = self.first[0]
            self.second.append(self.first.pop())
            return (value)
        else:
            while (len(self.second) > 1):        
                self.first.append(self.second.pop(0))
            value = self.second[0]
            self.first.append(self.second.pop())
            return (value)
        

    def empty(self) -> bool:
        if (len(self.first) == 0 and len(self.second) == 0):
            return True
        else:
            return False
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()