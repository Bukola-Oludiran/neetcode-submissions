class MyCalendar:
    
    def __init__(self):
        self.head = []
        

    def book(self, startTime: int, endTime: int) -> bool:
        
        for (L, R) in self.head:
            if startTime < R and endTime > L:
                return False

        self.head.append((startTime, endTime))
        return True    


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)