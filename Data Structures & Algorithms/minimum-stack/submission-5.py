class MinStack:

    def __init__(self):
        self.arr = []
        self.topp = -1
        self.minimum = 0
        self.minarr = []
        

    def push(self, val: int) -> None:
        if self.topp == -1:
            self.minimum = val
            self.minarr.append(self.minimum)
        else:
            if val <= self.minimum:
                self.minarr.append(val)
            self.minimum = min(self.minimum, val)

        
        self.arr.append(val)
        self.topp = self.topp + 1
        
        

    def pop(self) -> None:
        if self.top() == self.minarr[-1]:
            self.minarr.pop()
        if self.topp != -1:
            self.arr.pop()
            self.topp = self.topp - 1
        

    def top(self) -> int:
        return self.arr[self.topp]
        

    def getMin(self) -> int:
        print (self.minarr)
        return self.minarr[-1]
        
